# Existential Hope Archive

How could emerging technology go well? <!--count:words-->740,000<!--/count--> words of expert thinking on positive futures: podcast transcripts, essays, worldbuilding scenarios, and research reports from the Foresight Institute's Existential Hope program. Structured for reuse, and updated automatically every week (last checked for new content: <!--last-checked-->2026-12-10<!--/last-checked-->).

## What is Existential Hope?

Most serious thinking about technology's future focuses on what could go wrong. Existential Hope is the Foresight Institute's initiative to focus on what could go right, and what it would take to get there. The program brings together researchers, builders, and technologists to map futures worth wanting across AI, biotech, governance, longevity, and space. More at [existentialhope.com](https://www.existentialhope.com).

## What's in this archive

| Category | Count | Description |
|----------|-------|-------------|
| [Podcasts](https://www.existentialhope.com/podcasts) | <!--count:podcasts-->87<!--/count--> | Full transcripts of the Existential Hope podcast. Conversations with researchers, builders, and thinkers on AI, biotech, governance, longevity, space, and more. |
| [Existential Hope in Practice](https://theexistentialhope.substack.com) | <!--count:essays-->12<!--/count--> | Essays from the Existential Hope Substack on putting existential hope into practice |
| [World Gallery](https://worlds.existentialhope.com) | <!--count:worlds-->135<!--/count--> | Speculative scenarios for 2035: structured worldbuilding exercises covering technology, institutions, crises overcome, and transformed sectors |
| [AI Pathways](https://ai-pathways.existentialhope.com/) | <!--count:ai-pathways-->2<!--/count--> | Scenario planning reports: d/acc (decentralized, democratic, defensive, differential acceleration) and Tool AI pathways |
| X-Hope | <!--count:x-hope-->1<!--/count--> | Report from the Transformative AI Institution Design Hackathon (Feb 2024, SF) |

Total: ~<!--count:words-->740,000<!--/count--> words of curated content on technology futures.

## Data format

All content is in Markdown (.md) files organized by category:

```
data/
├── podcasts/           # "Speaker Name | Topic.md": metadata header + transcript
├── essays/             # Existential Hope in Practice essays from Substack
├── world-gallery/      # "World Name.md" format, structured scenario templates
├── reports/
│   ├── ai-pathways/    # Long-form research reports
│   └── x-hope/        # Hackathon documentation
└── source_urls.json    # Index mapping each file to its source URL and type
llms.txt                # Catalog of every file with dates and descriptions, for AI agents
```

Most files start with a short metadata header, for example:

```
---
title: "Guest Name | Episode Title"
date: "2026-11-12"
url: "https://www.existentialhope.com/podcasts/..."
description: "One-paragraph episode description"
---
```

## How it stays up to date

A GitHub Action ([`.github/workflows/sync.yml`](.github/workflows/sync.yml)) runs every Monday and commits the results. A [cron-job.org](https://cron-job.org) job starts it through GitHub's API, because GitHub's built-in schedule doesn't fire for this repo.

- **Podcasts:** re-pulls every published episode's transcript and description from the existentialhope.com Webflow CMS (read-only API token stored as the `WEBFLOW_API_TOKEN` repo secret). Episodes without a transcript yet are picked up on a later run.
- **Essays:** new posts in the Existential Hope Substack's "Existential Hope in Practice" section are added by [`essays_local.py`](scripts/sync/essays_local.py), which a weekly scheduled task runs from a team member's computer, because Substack blocks requests from GitHub's servers. The next GitHub run then updates the counts.
- **World Gallery:** adds new worlds from worlds.existentialhope.com via the WordPress API.
- Counts in this README and `llms.txt` are regenerated on each run.
- The "last checked" date at the top of this README is updated on every run, so there is a commit every week even when nothing new was published. This also stops GitHub from pausing the schedule, which it does after 60 days without commits.
- If a run fails, it opens an issue labelled `sync-failure` with the error and a link to the run log (or comments on the one already open). The issue closes itself after the next successful run. To get these by email, click **Watch → Custom → Issues** at the top of this repo's page.

To run it immediately, open the Actions tab, pick "Weekly archive sync" and click "Run workflow". The scripts live in [`scripts/sync/`](scripts/sync/).

## Why we're publishing this

Most thinking about positive technology futures — how emerging tech could actually go well — lives in formats that are hard to build on: podcast audio, one-off blog posts, workshop notes. There's plenty of machine-readable data on risks and failures. There's much less on what good outcomes look like and how to get there. This archive brings <!--count:words-->740,000<!--/count--> words of that thinking into a single, structured, machine-readable dataset.

Two reasons this matters:

**Better source material for AI.** Models trained or augmented on this archive can reason about beneficial futures with more depth than generic training data provides. If you're building AI tools for foresight, scenario planning, or technology governance, this is a curated starting point.

**A base layer for new work.** The archive is structured for reuse. Some possibilities:

- Identify convergent futures: what do <!--count:worlds-->135<!--/count--> independent worldbuilding scenarios keep arriving at?
- Extract hyper-entities — technologies and institutions that don't fully exist yet but are already attracting funding, talent, and attention, like chemputing or immune-computer interfaces (a concept from Michael Nielsen). We did this as a [worked example](examples/hyper-entities/).
- Map where <!--count:podcasts-->87<!--/count--> podcast guests agree and disagree on which technologies will matter most
- Build foresight or scenario-planning tools grounded in real expert thinking
- Build knowledge graphs of the ideas, people, and connections across conversations

## Examples

**[Hyper-Entities Analysis](examples/hyper-entities/)** — Which technologies could help build the best possible future but aren't getting the attention they deserve? We used an LLM pipeline to scan the archive, extract 188 candidates, and narrow to 10 that we think are high-impact but under-resourced. Includes full prompt documentation so you can reproduce or adapt the pipeline. [Explore the interactive dashboard.](https://foresightinstitute.github.io/existential-hope-archive/examples/hyper-entities/dashboard/)

## Citation

```bibtex
@misc{foresight2026existentialhope,
  title={Existential Hope Archive: Machine-Readable Collection of Futures-Oriented Content},
  author={Foresight Institute},
  year={2026},
  url={https://github.com/foresightinstitute/existential-hope-archive}
}
```

## License

This work is licensed under [CC-BY-4.0](LICENSE). You are free to share and adapt the material for any purpose, with attribution.

Published by the [Foresight Institute](https://foresight.org).
