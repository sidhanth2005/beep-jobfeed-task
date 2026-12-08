from pathlib import Path

Path("assets").mkdir(exist_ok=True)

svg = """<svg xmlns="http://www.w3.org/2000/svg" width="920" height="320" viewBox="0 0 920 320">
  <rect width="920" height="320" rx="14" fill="#0f172a"/>
  <text x="32" y="46" fill="#f8fafc" font-family="Segoe UI, Arial, sans-serif" font-size="22" font-weight="700">Beep Job Feed - Backend Pipeline and Verification</text>
  <text x="32" y="72" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="13">325 job records -> normalize_city, min_years, dedupe, search() -> FastAPI GET /jobs (newest first)</text>

  <rect x="32" y="104" width="260" height="176" rx="10" fill="#1e293b" stroke="#334155"/>
  <text x="50" y="134" fill="#38bdf8" font-family="Segoe UI, Arial, sans-serif" font-size="15" font-weight="700">1. Bug Fixes (tests/ untouched)</text>
  <text x="50" y="162" fill="#e2e8f0" font-family="Segoe UI, Arial, sans-serif" font-size="13">- Case-insensitive CITY_ALIASES</text>
  <text x="50" y="186" fill="#e2e8f0" font-family="Segoe UI, Arial, sans-serif" font-size="13">- min_years() uses lowest bound</text>
  <text x="50" y="210" fill="#e2e8f0" font-family="Segoe UI, Arial, sans-serif" font-size="13">- Case + city-normalized dedupe</text>
  <rect x="50" y="232" width="150" height="28" rx="6" fill="#065f46"/>
  <text x="62" y="251" fill="#a7f3d0" font-family="Segoe UI, Arial, sans-serif" font-size="12" font-weight="700">pytest: 3 passed (0.02s)</text>

  <rect x="330" y="104" width="260" height="176" rx="10" fill="#1e293b" stroke="#334155"/>
  <text x="348" y="134" fill="#a78bfa" font-family="Segoe UI, Arial, sans-serif" font-size="15" font-weight="700">2. search() Function</text>
  <text x="348" y="162" fill="#e2e8f0" font-family="Segoe UI, Arial, sans-serif" font-size="13">search(jobs, city=None,</text>
  <text x="360" y="182" fill="#e2e8f0" font-family="Segoe UI, Arial, sans-serif" font-size="13">role_contains=None,</text>
  <text x="360" y="202" fill="#e2e8f0" font-family="Segoe UI, Arial, sans-serif" font-size="13">fresher_only=True)</text>
  <text x="348" y="232" fill="#cbd5e1" font-family="Segoe UI, Arial, sans-serif" font-size="12">Sorted newest first by posted_on</text>
  <text x="348" y="252" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="12">Sample: Pune + analyst -> 1 match</text>

  <rect x="628" y="104" width="260" height="176" rx="10" fill="#1e293b" stroke="#334155"/>
  <text x="646" y="134" fill="#fbbf24" font-family="Segoe UI, Arial, sans-serif" font-size="15" font-weight="700">3. HTTP Endpoint</text>
  <text x="646" y="164" fill="#f8fafc" font-family="Consolas, monospace" font-size="12">GET /jobs?city=Pune&amp;q=analyst</text>
  <text x="646" y="192" fill="#e2e8f0" font-family="Segoe UI, Arial, sans-serif" font-size="13">- FastAPI + Uvicorn (app.py)</text>
  <text x="646" y="216" fill="#e2e8f0" font-family="Segoe UI, Arial, sans-serif" font-size="13">- Returns count + ordered jobs</text>
  <text x="646" y="248" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="12">Scope: local run within 90m limit</text>
</svg>
"""

readme = """# Beep Job Feed - Backend Solution

> Cleaner fresher job feed (`data/jobs.json`, 325 listings) with fixed normalization/deduplication, `search()` sorted newest first, and a FastAPI `GET /jobs` endpoint.

![Beep Job Feed Overview](assets/overview.svg)

## What Was Fixed and Built

| Component | File | Details |
| :--- | :--- | :--- |
| **City Normalization** | `jobfeed/feed.py` | Case-insensitive alias mapping (`bangalore` -> `Bengaluru`, `delhi` -> `New Delhi`, etc.) and title casing |
| **Experience Parsing** | `jobfeed/feed.py` | Extracts minimum required years (`0-2 yrs` -> `0`, `1-3 years` -> `1`) for fresher filtering (`<= 1` year) |
| **Deduplication** | `jobfeed/feed.py` | Case-insensitive deduplication across company, title, and normalized city (`tests/` left untouched) |
| **Search and Sorting** | `jobfeed/feed.py` | Added `search(jobs, city=None, role_contains=None, fresher_only=True)` sorted newest first by `posted_on` |
| **REST Endpoint** | `app.py` | Exposes `GET /jobs?city=Pune&q=analyst` returning JSON matches sorted newest first |
| **Engineering Notes** | `NOTES.md` | Concise summary of what broke, what changed, and what was intentionally left out |

## Quickstart

```bash
pip install -r requirements.txt
pytest -v
uvicorn app:app --reload