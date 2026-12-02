"""Add new worlds from the World Gallery (WordPress) at worlds.existentialhope.com.

Only worlds that aren't already in the archive are added; existing world files
are left as they are. Content comes from the WordPress REST API. If a world's
answers aren't in the API response (some form plugins store them as custom
fields), the script falls back to reading the published page.
"""

import html

from bs4 import BeautifulSoup

from common import (
    DATA, clean_text, frontmatter, get, html_to_md, norm_url, rel,
    safe_filename, unique_path, url_to_path, write_if_changed,
)

BASE = "https://worlds.existentialhope.com"
FOLDER = DATA / "world-gallery"
MIN_WORDS = 150


def all_worlds():
    worlds, page = [], 1
    while True:
        resp = get(f"{BASE}/wp-json/wp/v2/world", params={"per_page": 100, "page": page})
        worlds.extend(resp.json())
        if page >= int(resp.headers.get("X-WP-TotalPages", 1)):
            return worlds
        page += 1


def acf_to_md(acf):
    parts = []
    for key, value in (acf or {}).items():
        if isinstance(value, str) and value.strip():
            heading = key.replace("_", " ").strip().capitalize()
            parts.append(f"## {heading}\n\n{html_to_md(value).strip()}")
    return "\n\n".join(parts) + "\n" if parts else ""


def page_to_md(url):
    soup = BeautifulSoup(get(url).text, "html.parser")
    for tag in soup(["script", "style", "nav", "header", "footer", "form", "noscript", "svg"]):
        tag.decompose()
    node = soup.select_one(".entry-content") or soup.find("article") or soup.find("main") or soup.body
    return html_to_md(str(node)) if node else ""


def words(text):
    return len(text.split())


def sync(index):
    by_url = url_to_path(index)
    taken = set(index)
    added = []

    for world in all_worlds():
        url = world.get("link", "")
        if not url or norm_url(url) in by_url:
            continue
        title = clean_text(html.unescape(world.get("title", {}).get("rendered", "")))

        body = html_to_md(world.get("content", {}).get("rendered", ""))
        if words(body) < MIN_WORDS:
            body = acf_to_md(world.get("acf")) or body
        if words(body) < MIN_WORDS:
            body = page_to_md(url) or body
        if words(body) < 30:
            print(f"  Skipping {title!r}: no content found")
            continue

        meta = {"title": title, "date": (world.get("date") or "")[:10], "url": url}
        path = unique_path(FOLDER, safe_filename(title), taken)
        write_if_changed(path, frontmatter(meta) + body)
        index[rel(path)] = {"url": url, "type": "world-gallery"}
        taken.add(rel(path))
        by_url[norm_url(url)] = rel(path)
        added.append(title)

    print(f"  Worlds: {len(added)} added")
    return added
