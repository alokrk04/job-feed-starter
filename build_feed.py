"""Generate the static frontend feed from data/jobs.json."""
import json
from pathlib import Path

from jobfeed.feed import dedupe, is_fresher, load, normalize_city

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "public" / "jobs.json"


def build():
    jobs = [
        dict(job, city=normalize_city(job["city"]), fresher=is_fresher(job))
        for job in dedupe(load(ROOT / "data" / "jobs.json"))
    ]
    jobs.sort(key=lambda job: str(job.get("posted_on") or ""), reverse=True)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return jobs


if __name__ == "__main__":
    jobs = build()
    print(f"Wrote {len(jobs)} jobs to {OUT.relative_to(ROOT)}")
