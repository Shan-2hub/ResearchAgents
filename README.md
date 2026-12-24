# Topic 10 — Research Agents

Complete Topic 10 assessment implementation. The source project is packaged in `bundle/Topic10_Research_Agents_Complete.zip.b64` so the entire reproducible project can be restored from this public repository.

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

## Assessment coverage

- Query planning: 5 sub-queries, coverage tracking and one gap re-query pass.
- Source acquisition: HTTPX timeouts, descriptive user agent, robots.txt checks, per-host rate limiting, response-size limits and HTML cleaning.
- Source triage: authority, recency and independence scoring.
- Contradiction handling: conflicts preserved and reported with both evidence-span citations.
- Citation integrity: span-level citations, successful verification gate and deliberate broken-citation test.
- Evidence: 50-document offline corpus, 20 citable spans across 5 synthetic fixture sources, structured traces, logs and benchmark results.
- Adversarial reviewer: counter-evidence pass over the loaded fixture claims.

## Validation scope

The recorded run reports 21 passing tests, 5/5 query coverage, 0 citation failures, one controlled fixture contradiction and 15/15 benchmark runs resolved (100%). The corpus and benchmark are synthetic/offline fixtures, not live-web research. The live HTTP fetcher is implemented, but a real external-source crawl was not part of this validation. The $0 API cost excludes hosting, compute, human review and engineering time.

## Project files

After running `python unpack_bundle.py`, the full source tree is extracted under `Topic10_Research_Agents/`. See its README for detailed setup, task-by-task instructions and the 300-word reflection.

## Read-only showcase

A static, read-only overview is published separately from the research agent. It does not expose arbitrary code execution or remote shell access.
