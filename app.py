"""Safe web wrapper for the offline-first Topic 10 research pipeline.

The public demo only runs the bundled offline fixture corpus. It does not accept
URLs or perform arbitrary outbound fetches, avoiding SSRF and unrestricted crawling.
"""
from __future__ import annotations
import asyncio, csv, json, shutil, sys, tempfile
from pathlib import Path
from typing import Any
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parent
PROJECT_DIR = ROOT / "Topic10_Research_Agents"
if not PROJECT_DIR.exists():
    raise RuntimeError("Project source missing. Run python unpack_bundle.py during build.")
sys.path.insert(0, str(PROJECT_DIR))
from research_agent import run_research  # noqa: E402

SITE_FILE = ROOT / "site" / "index.html"
RUN_SLOTS = asyncio.Semaphore(2)
app = FastAPI(title="Topic 10 Research Agent", version="1.0.0",
              description="Evidence-first research demo using a bundled offline corpus.")
app.add_middleware(CORSMiddleware, allow_origins=[
    "https://research-agents-showcase.vercel.app",
    "https://research-agents-showcase-shan-2hubs-projects.vercel.app",
    "https://research-agents-showcase-git-main-shan-2hubs-projects.vercel.app",
], allow_credentials=False, allow_methods=["GET", "POST"], allow_headers=["Content-Type"])

class ResearchRequest(BaseModel):
    question: str = Field(min_length=8, max_length=500)

def _read_json(path: Path, default: Any = None) -> Any:
    try: return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError): return default

def _execute_research(question: str) -> dict[str, Any]:
    with tempfile.TemporaryDirectory(prefix="topic10-research-") as tmp:
        workspace = Path(tmp)
        shutil.copytree(PROJECT_DIR / "corpus", workspace / "corpus")
        shutil.copytree(PROJECT_DIR / "scenarios", workspace / "scenarios")
        metrics = run_research(question=question, output_dir=workspace)
        brief = (workspace / "brief.md").read_text(encoding="utf-8")
        coverage = _read_json(workspace / "evidence" / "coverage_before_after.json", {})
        citation = _read_json(workspace / "evidence" / "citation_verification.json", {})
        adversarial = _read_json(workspace / "evidence" / "adversarial_review.json", {})
        trace = _read_json(workspace / "traces" / "research_trace.json", {})
        scores_path = workspace / "evidence" / "source_scores.csv"
        with scores_path.open(newline="", encoding="utf-8") as handle:
            source_scores = list(csv.DictReader(handle))
        conflicts = next((e.get("conflicts", []) for e in trace.get("events", [])
                          if e.get("step") == "contradiction_detection"), [])
        return {"status":"success","mode":"offline_fixture_corpus","metrics":metrics,
                "coverage":coverage,"citation_verification":citation,
                "source_scores":source_scores,"contradictions":conflicts,
                "adversarial_review":adversarial,"brief_markdown":brief}

@app.get("/", include_in_schema=False)
async def home():
    if not SITE_FILE.exists(): raise HTTPException(status_code=404, detail="Showcase page unavailable")
    return FileResponse(SITE_FILE)

@app.get("/healthz")
async def healthz(): return {"status":"ok","mode":"offline_fixture_corpus"}

@app.get("/api/status")
async def status():
    return {"status":"ready","research_mode":"offline_fixture_corpus",
            "arbitrary_url_fetching":False,"max_question_characters":500,
            "max_concurrent_runs":2}

@app.post("/api/research")
async def research(request: ResearchRequest):
    question=request.question.strip()
    if len(question)<8: raise HTTPException(status_code=422,detail="Please enter a more specific research question.")
    try: await asyncio.wait_for(RUN_SLOTS.acquire(),timeout=15)
    except asyncio.TimeoutError: raise HTTPException(status_code=429,detail="Research capacity is busy. Try again shortly.")
    try: return await asyncio.to_thread(_execute_research,question)
    except Exception as exc: raise HTTPException(status_code=500,detail=f"Research run failed: {type(exc).__name__}")
    finally: RUN_SLOTS.release()
