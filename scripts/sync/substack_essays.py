"""Pull "Existential Hope in Practice" essays from the Substack.

Uses Substack's public archive API, so the first run backfills every past
essay, not just the ones in the RSS feed. A post counts if its section or
one of its tags matches SUBSTACK_LABEL. Posts already checked are listed in
substack_checked.json so later runs only look at new posts.
"""

import json
import os
import re
from pathlib import Path

from common import (
    DATA, clean_text, frontmatter, get, html_to_md, norm_url, rel,
    safe_filename, unique_path, url_to_path, write_if_changed,
)

PUB = os.environ.get("SUBSTACK_URL", "https://theexistentialhope.substack.com").rstrip("/")
LABEL = os.environ.get("SUBSTACK_LABEL", "Existential Hope in Practice")
FOLDER = DATA / "essays"
CHECKED_PATH = Path(__file__).with_name("substack_checked.json")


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


def sync(index):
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
        added.append(meta["title"])

    if not added and not any(v["type"] == "essay" for v in index.values()):
        # Don't record these posts as checked, so a corrected label re-scans them.
        raise RuntimeError(
            f"No posts labeled {LABEL!r} found. Labels seen: {sorted(seen_labels)}. "
            "Set SUBSTACK_LABEL in the workflow to the right one."
        )
    CHECKED_PATH.write_text(json.dumps(sorted(checked), indent=0) + "\n")
    print(f"  Essays: {len(added)} added")
    return added
