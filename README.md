# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a deduplicated, fresher-friendly feed.

## Backend

```sh
pip install -r requirements.txt
pytest -q
uvicorn app:app --reload
```

Try `GET /jobs?city=Pune&q=analyst` or `GET /health`.

## Frontend

```sh
python build_feed.py  # regenerate public/jobs.json from jobfeed/feed.py
python -m http.server 8000 --directory public
```

Open <http://localhost:8000>. The static site defaults to fresher roles, with a Fresher/Experienced switch, a normalized city filter, live role/company search, and a result count.

Deploy: enable **Settings → Pages → Source: GitHub Actions**; `.github/workflows/deploy-pages.yml` publishes `public/` on every push to `main` or `master`. The generated `public/jobs.json` is committed, so deployment needs no build step.
# job-feed-starter
