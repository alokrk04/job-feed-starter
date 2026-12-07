from fastapi.testclient import TestClient

from app import app
from jobfeed.feed import min_years, search

JOBS = [
    {"id": "J1", "title": "Data Analyst", "company": "Acme Labs", "city": "bangalore",
     "experience": "0-2 yrs", "posted_on": "2026-11-01", "url": "https://x/1"},
    {"id": "J2", "title": "DATA ANALYST", "company": "Acme Labs", "city": "Bengaluru",
     "experience": "0-2 yrs", "posted_on": "2026-11-01", "url": "https://x/1?utm_source=feed"},
    {"id": "J3", "title": "Data Analyst", "company": "Acme Labs", "city": "Pune",
     "experience": "3-5 years", "posted_on": "2026-11-10", "url": "https://x/3"},
    {"id": "J4", "title": "Backend Engineer", "company": "Beta", "city": "PUNE",
     "experience": "Fresher", "posted_on": "2026-11-07", "url": "https://x/4"},
    {"id": "J5", "title": "Marketing Intern", "company": "Beta", "city": "Pune",
     "experience": "Internship", "posted_on": "2026-11-20", "url": "https://x/5"},
]

client = TestClient(app)


def test_search_city_alias_role_and_dedupe():
    out = search(JOBS, city="bangalore", role_contains="ANALYST")
    assert [j["id"] for j in out] == ["J1"]
    assert out[0]["city"] == "Bengaluru"


def test_search_fresher_only_filters_and_sorts_newest_first():
    out = search(JOBS, city="PUNE")
    assert [j["id"] for j in out] == ["J5", "J4"]


def test_search_can_include_non_freshers():
    out = search(JOBS, city="Pune", fresher_only=False)
    assert [j["id"] for j in out] == ["J5", "J3", "J4"]


def test_jobs_endpoint_filters_pune_analysts():
    res = client.get("/jobs", params={"city": "Pune", "q": "analyst"})
    assert res.status_code == 200
    data = res.json()
    assert data
    for job in data:
        assert job["city"] == "Pune"
        assert "analyst" in job["title"].lower()
        assert min_years(job["experience"]) <= 1
    dates = [job["posted_on"] for job in data]
    assert dates == sorted(dates, reverse=True)


def test_healthcheck():
    assert client.get("/").status_code == 200
    assert client.get("/health").json() == {"status": "ok"}
