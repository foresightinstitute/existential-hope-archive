"""Pull "Existential Hope in Practice" essays from the Substack.

Uses Substack's public archive API, so the first run backfills every past
essay, not just the ones in the RSS feed. A post counts if its section or
one of its tags matches SUBSTACK_LABEL. Posts already checked are listed in
substack_checked.json so later runs only look at new posts.

If Substack refuses the API (it has answered GitHub's servers with 403),
the run falls back to the section's own RSS feed, which lists its latest
posts. That is enough for a weekly check, but it can't backfill.
"""

import json
import os
import re
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path

import requests

from common import (
    DATA, clean_text, frontmatter, get, html_to_md, norm_url, rel,
    safe_filename, unique_path, url_to_path, write_if_changed,
)

PUB = os.environ.get("SUBSTACK_URL", "https://theexistentialhope.substack.com").rstrip("/")
LABEL = os.environ.get("SUBSTACK_LABEL", "Existential Hope in Practice")
FOLDER = DATA / "essays"
CHECKED_PATH = Path(__file__).with_name("substack_checked.json")
RSS_CONTENT = "{http://purl.org/rss/1.0/modules/content/}encoded"
RSS_CREATOR = "{http://purl.org/dc/elements/1.1/}creator"


def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", (text or "").lower()).strip("-")


def labels(post):
    found = set()
    for tag in post.get("postTags") or []:
        found.update({slugify(tag.get("name")), slugify(tag.get("slug"))})
    for key in ("section_name", "section_slug"):
        found.add(slugify(post.get(key)))
    section = post.get("section") or {}
    if isinstance(section, dict):
        found.update({slugify(section.get("name")), slugify(section.get("slug"))})
    found.discard("")
    return found


def archive():
    """All posts, newest first. The API pages with a cursor (max 25 per page)."""
    posts, cursor = [], None
    while True:
        params = {"sort": "new", "limit": 25}
        if cursor:
            params["cursor"] = cursor
        page = get(f"{PUB}/api/v1/archive", params=params).json()
        posts.extend(page.get("posts") or [])
        cursor = page.get("nextCursor")
        if not cursor:
            return posts


def feed_posts():
    """The section's RSS feed (its latest posts), as dicts shaped like API posts."""
    feed = get(f"{PUB}/feed", params={"section": slugify(LABEL)})
    for item in ET.fromstring(feed.content).iterfind("./channel/item"):
        date = item.findtext("pubDate")
        yield {
            "title": item.findtext("title"),
            "subtitle": item.findtext("description"),
            "publishedBylines": [{"name": item.findtext(RSS_CREATOR) or ""}],
            "post_date": parsedate_to_datetime(date).date().isoformat() if date else "",
            "canonical_url": item.findtext("link"),
            "body_html": item.findtext(RSS_CONTENT) or "",
        }


def save(post, url, index, taken):
    """Write one essay file and record it in the index. Returns its title."""
    body = html_to_md(post.get("body_html") or "")
    authors = ", ".join(b.get("name", "") for b in post.get("publishedBylines") or [])
    meta = {
        "title": clean_text(post.get("title")),
        "subtitle": clean_text(post.get("subtitle")),
        "author": authors,
        "date": (post.get("post_date") or "")[:10],
        "url": url,
        "paywalled": "true" if post.get("audience") == "only_paid" else "",
    }
    path = unique_path(FOLDER, safe_filename(meta["title"]), taken)
    write_if_changed(path, frontmatter(meta) + body)
    index[rel(path)] = {"url": url, "type": "essay"}
    taken.add(rel(path))
    return meta["title"]


def sync_from_feed(index):
    by_url = url_to_path(index)
    taken = set(index)
    added = []
    for post in feed_posts():
        url = post["canonical_url"]
        if url and norm_url(url) not in by_url:
            added.append(save(post, url, index, taken))
    print(f"  Essays (from RSS feed): {len(added)} added")
    return added


def sync(index):
    try:
        return sync_from_api(index)
    except requests.HTTPError as err:
        if err.response is None or err.response.status_code != 403:
            raise
        print(f"  Substack API refused the request ({err}); using the RSS feed instead")
        return sync_from_feed(index)


def sync_from_api(index):
    target = slugify(LABEL)
    checked = set(json.loads(CHECKED_PATH.read_text())) if CHECKED_PATH.exists() else set()
    by_url = url_to_path(index)
    taken = set(index)
    added, seen_labels = [], set()

    for summary in archive():
        url = summary.get("canonical_url") or f"{PUB}/p/{summary.get('slug')}"
        post_id = str(summary.get("id"))
        if post_id in checked or norm_url(url) in by_url:
            checked.add(post_id)
            continue

        post = get(f"{PUB}/api/v1/posts/{summary['slug']}").json()
        post_labels = labels(summary) | labels(post)
        seen_labels |= post_labels
        checked.add(post_id)
        if target not in post_labels:
            continue

        added.append(save(post, url, index, taken))

    if not added and not any(v["type"] == "essay" for v in index.values()):
        # Don't record these posts as checked, so a corrected label re-scans them.
        raise RuntimeError(
            f"No posts labeled {LABEL!r} found. Labels seen: {sorted(seen_labels)}. "
            "Set SUBSTACK_LABEL in the workflow to the right one."
        )
    CHECKED_PATH.write_text(json.dumps(sorted(checked), indent=0) + "\n")
    print(f"  Essays: {len(added)} added")
    return added
