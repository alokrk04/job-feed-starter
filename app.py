from pathlib import Path

from fastapi import FastAPI

from jobfeed.feed import load, search

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "data" / "jobs.json"

app = FastAPI(title="Fresher Job Feed")


def _jobs():
    return load(DATA_FILE)


@app.get("/")
def root():
    return {"status": "ok", "jobs": "/jobs"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/jobs")
def jobs(city: str | None = None, q: str | None = None, fresher_only: bool = True):
    return search(_jobs(), city=city, role_contains=q, fresher_only=fresher_only)
