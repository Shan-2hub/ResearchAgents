# Topic 10 — Research Agents

Complete Topic 10 assessment implementation. The complete source project is stored in this public repository as a compressed XZ archive split into text-safe parts under `bundle_parts/`. Restore the full project with the included extraction script.

## Restore the source project

Python 3.11+ is required.

```powershell
python unpack_bundle.py
cd Topic10_Research_Agents
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest -q
python run_demo.py
python verify_citations.py
python broken_citation_demo.py
python benchmark.py
```

The bundle restoration script concatenates all `bundle_parts/part_*.txt` files, decodes the archive, and checks archive paths before extraction.

## Assessment coverage

- Query planning: 5 sub-queries, coverage tracking and one gap re-query pass.
- Source acquisition: HTTPX timeouts, descriptive user agent, robots.txt checks, per-host rate limiting, response-size limits and HTML cleaning.
- Source triage: authority, recency and independence scoring.
- Contradiction handling: conflicts preserved and reported with both evidence-span citations.
- Citation integrity: span-level citations, successful verification gate and deliberate broken-citation test.
- Evidence: 50-document offline corpus, 20 citable spans across 5 synthetic fixture sources, structured traces, logs and benchmark results.
- Adversarial reviewer: counter-evidence pass over the loaded fixture claims.

## Validation scope

The recorded local run reports 21 passing tests, 5/5 query coverage, 0 citation failures, one controlled fixture contradiction and 15/15 benchmark runs resolved (100%). The corpus and benchmark are synthetic/offline fixtures, not live-web research. The live HTTP fetcher is implemented, but a real external-source crawl was not part of this validation. The $0 API cost excludes hosting, compute, human review and engineering time.

## Continuous integration

GitHub Actions runs source restoration, pytest, normal citation verification, the deliberate broken-citation test, and the 15-trial benchmark for pushes and pull requests to `main`. Evidence and trace folders are uploaded as a workflow artifact.

## Read-only showcase

The static project overview is under `site/` and is deployed separately from the research agent. It does not expose remote code execution.

Full source details, task-by-task instructions and the 300-word reflection are in `Topic10_Research_Agents/README.md` after restoration.
