"""Regenerate the README counts, the README's last-checked date and llms.txt."""

import json
import re
from datetime import datetime, timezone
from urllib.parse import quote

from common import DATA, ROOT, rel

RAW = "https://raw.githubusercontent.com/foresightinstitute/existential-hope-archive/main/"


def read_meta(path):
    text = path.read_text(encoding="utf-8")
    meta = {}
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        for line in text[4:end].splitlines():
            key, _, value = line.partition(": ")
            try:
                meta[key] = json.loads(value)
            except json.JSONDecodeError:
                meta[key] = value
    meta.setdefault("title", path.stem)
    return meta, text


def files(folder):
    return sorted((DATA / folder).rglob("*.md"), key=lambda p: p.name.lower())


def counts():
    total_words = sum(len(p.read_text(encoding="utf-8").split()) for p in DATA.rglob("*.md"))
    return {
        "podcasts": len(files("podcasts")),
        "worlds": len(files("world-gallery")),
        "essays": len(files("essays")) if (DATA / "essays").exists() else 0,
        "ai-pathways": len(files("reports/ai-pathways")),
        "x-hope": len(files("reports/x-hope")),
        "words": f"{total_words // 10_000 * 10_000:,}",
    }


def update_readme(c):
    path = ROOT / "README.md"
    text = path.read_text(encoding="utf-8")
    for key, value in c.items():
        text = re.sub(
            rf"<!--count:{key}-->.*?<!--/count-->",
            f"<!--count:{key}-->{value}<!--/count-->",
            text,
        )
    # Updated on every run, so the weekly sync always commits something. That
    # shows readers the archive is current and keeps GitHub from pausing the
    # schedule after 60 days without commits.
    today = datetime.now(timezone.utc).date().isoformat()
    text = re.sub(
        r"<!--last-checked-->.*?<!--/last-checked-->",
        f"<!--last-checked-->{today}<!--/last-checked-->",
        text,
    )
    path.write_text(text, encoding="utf-8")


def link(path):
    return RAW + quote(rel(path))


def entry(path, extra_keys=("description",)):
    meta, _ = read_meta(path)
    line = f"- [{meta['title']}]({link(path)})"
    details = [meta.get("date", "")] + [meta.get(k, "") for k in extra_keys]
    details = [d for d in details if d]
    return line + (": " + " — ".join(details) if details else "")


def write_llms_txt(c):
    out = [
        "# Existential Hope Archive",
        "",
        "> Machine-readable archive of the Foresight Institute's Existential Hope program: "
        "podcast transcripts, Existential Hope in Practice essays, World Gallery scenarios "
        "and research reports. All files are Markdown; most start with a short metadata "
        "header (title, date, url, description). Updated automatically every week.",
        "",
        "Tips for agents: clone the repo and use exact-text search (grep) for quotes. "
        "Podcast files are transcripts from existentialhope.com; a few older ones are "
        "summaries rather than verbatim, so check the audio before quoting publicly.",
        "",
        f"## Podcasts ({c['podcasts']})",
        "",
        *[entry(p) for p in files("podcasts")],
        "",
    ]
    if c["essays"]:
        out += [f"## Existential Hope in Practice essays ({c['essays']})", "",
                *[entry(p, ("subtitle",)) for p in files("essays")], ""]
    out += [
        f"## World Gallery ({c['worlds']})", "",
        *[entry(p, ()) for p in files("world-gallery")], "",
        "## Reports", "",
        *[entry(p, ()) for p in files("reports")], "",
        "## Optional", "",
        f"- [Source index]({RAW}data/source_urls.json): maps each file to its original URL and type",
        "",
    ]
    (ROOT / "llms.txt").write_text("\n".join(out), encoding="utf-8")


def build():
    c = counts()
    update_readme(c)
    write_llms_txt(c)
    print(f"  Index: {c}")
