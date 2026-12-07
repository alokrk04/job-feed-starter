"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json
import re

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}


def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)


def normalize_city(city):
    c = " ".join(city.strip().split())
    return CITY_ALIASES.get(c.casefold(), c.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.casefold()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(map(int, nums)) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1


def _dedupe_key(job):
    return (
        " ".join(job["company"].casefold().split()),
        " ".join(job["title"].casefold().split()),
        normalize_city(job["city"]).casefold(),
    )


def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = _dedupe_key(j)
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out


def _clean(job):
    return dict(job, city=normalize_city(job["city"]))


def fresher_feed(jobs):
    return [_clean(j) for j in dedupe(jobs) if is_fresher(j)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city, role text and fresher-friendliness; newest first."""
    city_key = normalize_city(city) if city else None
    role_key = role_contains.strip().casefold() if role_contains else None
    out = []
    for job in dedupe(jobs):
        job = _clean(job)
        if city_key and job["city"] != city_key:
            continue
        if role_key and role_key not in job["title"].casefold():
            continue
        if fresher_only and not is_fresher(job):
            continue
        out.append(job)
    return sorted(out, key=lambda j: str(j.get("posted_on") or ""), reverse=True)
