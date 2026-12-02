"""Shared helpers for the archive sync scripts."""

import html
import json
import re
import time
from pathlib import Path

import requests
from markdownify import markdownify

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
INDEX_PATH = DATA / "source_urls.json"

USER_AGENT = (
    "Mozilla/5.0 (compatible; ExistentialHopeArchiveSync/1.0; "
    "+https://github.com/foresightinstitute/existential-hope-archive)"
)

session = requests.Session()
session.headers["User-Agent"] = USER_AGENT


def get(url, **kwargs):
    """GET with a few retries on rate limits and server errors."""
    for attempt in range(5):
        resp = session.get(url, timeout=60, **kwargs)
        if resp.status_code == 429 or resp.status_code >= 500:
            wait = int(resp.headers.get("Retry-After", 0) or 0) or 2 ** (attempt + 2)
            print(f"  {resp.status_code} from {url}, retrying in {wait}s")
            time.sleep(wait)
            continue
        resp.raise_for_status()
        return resp
    resp.raise_for_status()
    return resp


# ---------- index ----------

def load_index():
    if INDEX_PATH.exists():
        return json.loads(INDEX_PATH.read_text(encoding="utf-8"))
    return {}


def save_index(index):
    ordered = dict(sorted(index.items(), key=lambda kv: kv[0].lower()))
    INDEX_PATH.write_text(
        json.dumps(ordered, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


def norm_url(url):
    return (url or "").strip().lower().rstrip("/").replace("http://", "https://")


def url_to_path(index):
    return {norm_url(v["url"]): k for k, v in index.items()}


# ---------- text ----------

def html_to_md(raw_html):
    if not raw_html:
        return ""
    md = markdownify(raw_html, heading_style="ATX", bullets="-")
    md = md.replace("‍", "").replace(" ", " ")
    md = re.sub(r"[ \t]+\n", "\n", md)
    md = re.sub(r"\n{3,}", "\n\n", md)
    return md.strip() + "\n"


def clean_text(value):
    """Plain single-line text from a field that may contain HTML."""
    if not value:
        return ""
    text = re.sub(r"<(br|/?(p|div|li|h[1-6]))\b[^>]*>", " ", str(value), flags=re.I)
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text).replace("‍", "").replace(" ", " ")
    return re.sub(r"\s+", " ", text).strip()


def safe_filename(name, max_len=150):
    name = clean_text(name)
    name = name.replace("/", "-").replace("\\", "-")
    name = re.sub(r'[<>:"*?\x00-\x1f]', "", name).strip(" .")
    return (name[:max_len].rstrip(" .") or "untitled") + ".md"


def unique_path(folder, filename, taken):
    """Avoid overwriting a different item that happens to share a title."""
    path = folder / filename
    stem, n = path.stem, 2
    while rel(path) in taken:
        path = folder / f"{stem} ({n}).md"
        n += 1
    return path


def yaml_value(value):
    return json.dumps(value, ensure_ascii=False)


def frontmatter(fields):
    lines = ["---"]
    for key, value in fields.items():
        if value:
            lines.append(f"{key}: {yaml_value(value)}")
    lines.append("---")
    return "\n".join(lines) + "\n\n"


def write_if_changed(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_text(encoding="utf-8") == content:
        return False
    path.write_text(content, encoding="utf-8")
    return True


def rel(path):
    """Repo-relative path with forward slashes, as stored in source_urls.json."""
    return path.relative_to(ROOT).as_posix()
