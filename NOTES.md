# Notes

- Bug: `min_years` read the last number (`"0-2 yrs"` -> 2), dropping freshers; now takes the minimum.
- Bug: city aliases and dedupe keys were case-sensitive; all keys now normalize case and whitespace first.
- Kept `search()` and the FastAPI `/jobs` API; added `build_feed.py` to reuse `dedupe`/`normalize_city`/`is_fresher`.
- Built mobile-first `public/` UI: fresher/experienced switch, normalized city dropdown, live role/company search, result count, job cards.
- Added a GitHub Pages workflow; `public/jobs.json` is committed so no Python build is needed.
- Added `tests/test_search.py`, `pyproject.toml` (pytest path + httpx fallback filter), `requirements.txt` (incl. httpx2), and `Procfile`.
- Threw away nothing; URL tracking params are ignored because dedupe keys on company/title/city.
