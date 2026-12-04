"""Weekly sync: pull new content from each source, then rebuild the indexes.

Each source runs independently, so one failing source doesn't block the
others. Failures are written to sync_failures.txt, which makes the workflow
run fail (and email the repo admins) after the successful changes are saved.

Run locally with:  python scripts/sync/run.py [podcasts] [essays] [worlds]
"""

import sys
import traceback

import build_index
import substack_essays
import webflow_podcasts
import wp_worlds
from common import ROOT, load_index, save_index

SOURCES = {
    "podcasts": webflow_podcasts.sync,
    "essays": substack_essays.sync,
    "worlds": wp_worlds.sync,
}


def main(selected):
    index = load_index()
    failures, summary = [], []
    for name in selected:
        print(f"== {name}")
        try:
            added = SOURCES[name](index)
            if added:
                summary.append(f"{len(added)} {name}")
        except Exception as exc:
            traceback.print_exc()
            failures.append(f"{name}: {exc}")
        save_index(index)

    build_index.build()

    (ROOT / "sync_summary.txt").write_text(", ".join(summary) or "no new content", encoding="utf-8")
    failure_file = ROOT / "sync_failures.txt"
    if failures:
        failure_file.write_text("\n".join(failures) + "\n", encoding="utf-8")
        print("\nFAILED:\n" + "\n".join(failures))
    elif failure_file.exists():
        failure_file.unlink()


if __name__ == "__main__":
    main(sys.argv[1:] or list(SOURCES))
