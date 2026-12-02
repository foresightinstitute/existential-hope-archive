"""Pull podcast transcripts and descriptions from the Webflow CMS.

Every run re-pulls all published episodes, so corrections made on the website
also reach the archive. Episodes whose transcript field is still empty are
skipped and picked up on a later run.

Each episode is matched to its existing file so it is updated, never
duplicated: first by its Webflow item ID (stored in source_urls.json, so a
changed slug or title doesn't matter), then by its website URL, and last by
title, for older files that link somewhere else (e.g. YouTube).

Field names are detected automatically. If detection picks the wrong field,
set any of these environment variables (in .github/workflows/sync.yml) to the
field slug shown in the run log:
  WEBFLOW_COLLECTION, WEBFLOW_TRANSCRIPT_FIELD, WEBFLOW_DESCRIPTION_FIELD,
  WEBFLOW_DATE_FIELD, WEBFLOW_GUEST_FIELD
"""

import os
import re
from pathlib import PurePosixPath

from common import (
    DATA, ROOT, clean_text, frontmatter, get, html_to_md, norm_url,
    rel, safe_filename, unique_path, url_to_path, write_if_changed,
)

API = "https://api.webflow.com/v2"
SITE_DOMAIN = "existentialhope.com"
SITE_BASE = "https://www.existentialhope.com"
FOLDER = DATA / "podcasts"


HEADERS = {"accept": "application/json"}


def title_key(text):
    """A title reduced to letters and digits (and without a " (2)" suffix), for matching."""
    text = re.sub(r"\s*\(\d+\)$", "", text or "")
    return re.sub(r"[\W_]+", "", text.casefold())


def api(path, **params):
    # The token is sent only to the Webflow API, never to other sites.
    return get(f"{API}{path}", params=params, headers=HEADERS).json()


def pick_site():
    sites = api("/sites")["sites"]
    for site in sites:
        domains = [d.get("url", "") for d in site.get("customDomains", [])]
        if any(SITE_DOMAIN in d for d in domains):
            return site
    if len(sites) == 1:
        return sites[0]
    names = [s.get("displayName") for s in sites]
    raise RuntimeError(f"Could not tell which Webflow site to use: {names}")


def pick_collection(site_id):
    collections = api(f"/sites/{site_id}/collections")["collections"]
    print("  Collections:", ", ".join(f"{c['displayName']} ({c['slug']})" for c in collections))
    wanted = os.environ.get("WEBFLOW_COLLECTION", "").strip().lower()
    if wanted:
        for c in collections:
            if wanted in (c["slug"].lower(), c["displayName"].lower(), c["id"]):
                return c
        raise RuntimeError(f"WEBFLOW_COLLECTION={wanted!r} not found")
    candidates = [
        c for c in collections
        if "podcast" in (c["slug"] + c["displayName"]).lower()
        or "episode" in (c["slug"] + c["displayName"]).lower()
    ]
    for c in candidates:
        fields = api(f"/collections/{c['id']}")["fields"]
        if any("transcript" in (f["slug"] + f["displayName"]).lower() for f in fields):
            return c
    if candidates:
        return candidates[0]
    raise RuntimeError("No podcast collection found; set WEBFLOW_COLLECTION")


def find_field(fields, env_var, keywords, types, exclude=()):
    override = os.environ.get(env_var, "").strip()
    if override:
        return override
    for kw in keywords:
        for f in fields:
            label = (f["slug"] + " " + f["displayName"]).lower()
            if kw in label and f["type"] in types and f["slug"] not in exclude:
                return f["slug"]
    return None


def all_items(collection_id):
    items, offset = [], 0
    while True:
        page = api(f"/collections/{collection_id}/items/live", limit=100, offset=offset)
        items.extend(page.get("items", []))
        total = page.get("pagination", {}).get("total", 0)
        offset += 100
        if offset >= total:
            return items


def sync(index):
    token = os.environ.get("WEBFLOW_API_TOKEN")
    if not token:
        raise RuntimeError("WEBFLOW_API_TOKEN secret is not set")
    HEADERS["Authorization"] = f"Bearer {token}"
    site = pick_site()
    print(f"  Site: {site.get('displayName')}")
    collection = pick_collection(site["id"])
    fields = api(f"/collections/{collection['id']}")["fields"]

    print("  Fields:", ", ".join(f"{f['slug']} [{f['type']}]" for f in fields))
    text_types = {"PlainText", "RichText"}
    transcript_f = find_field(fields, "WEBFLOW_TRANSCRIPT_FIELD", ["transcript"], {"RichText", "PlainText"})
    if not transcript_f:
        rich = [f["slug"] for f in fields if f["type"] == "RichText"]
        raise RuntimeError(f"No transcript field found; set WEBFLOW_TRANSCRIPT_FIELD to one of {rich}")
    description_f = find_field(
        fields, "WEBFLOW_DESCRIPTION_FIELD",
        ["description", "summary", "excerpt", "intro", "about", "teaser"], text_types,
        exclude={transcript_f, "name", "slug"},
    )
    date_f = find_field(fields, "WEBFLOW_DATE_FIELD", ["publish", "release", "date"], {"DateTime"})
    guest_f = find_field(fields, "WEBFLOW_GUEST_FIELD", ["guest", "speaker"], {"PlainText"})
    print(f"  Using transcript={transcript_f} description={description_f} date={date_f} guest={guest_f}")

    def item_url(item):
        return f"{SITE_BASE}/{collection['slug']}/{item.get('fieldData', {}).get('slug')}"

    live = [i for i in all_items(collection["id"]) if not (i.get("isDraft") or i.get("isArchived"))]
    live_ids = {i["id"] for i in live}
    live_urls = {norm_url(item_url(i)) for i in live}

    by_id = {v["webflow_id"]: k for k, v in index.items() if v.get("webflow_id")}
    by_url = url_to_path(index)
    # Podcast files that no live episode points to, by ID or URL. An episode
    # with no other match adopts the one with the same title.
    orphans = {
        title_key(PurePosixPath(k).stem): k
        for k, v in index.items()
        if v["type"] == "podcast"
        and v.get("webflow_id") not in live_ids
        and norm_url(v["url"]) not in live_urls
    }
    taken = set(index)
    added, updated, skipped = [], [], 0

    for item in live:
        data = item.get("fieldData", {})
        transcript = html_to_md(data.get(transcript_f) or "")
        if len(transcript.split()) < 50:
            skipped += 1
            continue

        title = clean_text(data.get("name"))
        url = item_url(item)
        date = (data.get(date_f) if date_f else None) or item.get("lastPublished") or item.get("createdOn") or ""
        meta = {
            "title": title,
            "guest": clean_text(data.get(guest_f)) if guest_f else "",
            "date": date[:10],
            "url": url,
            "description": clean_text(data.get(description_f)) if description_f else "",
        }

        existing = (
            by_id.get(item["id"])
            or by_url.get(norm_url(url))
            or orphans.pop(title_key(title), None)
        )
        path = ROOT / existing if existing else unique_path(FOLDER, safe_filename(title), taken)
        if write_if_changed(path, frontmatter(meta) + transcript):
            (updated if existing else added).append(title)
        index[rel(path)] = {"url": url, "type": "podcast", "webflow_id": item["id"]}
        taken.add(rel(path))
        by_url[norm_url(url)] = rel(path)
        by_id[item["id"]] = rel(path)

    print(f"  Podcasts: {len(added)} added, {len(updated)} updated, {skipped} skipped (no transcript yet)")
    return added
