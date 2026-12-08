# Beep Job Feed - Backend Engineering Task

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.165+-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Pytest](https://img.shields.io/badge/Tests-3%20Passed-10B981?style=for-the-badge&logo=pytest&logoColor=white)](tests/test_feed.py)

> Fresher job feed and search API built on `data/jobs.json` (325 records) in Python and FastAPI.

![Beep Job Feed Banner](assets/pipeline-banner.webp)

## Architecture Flow

![Pipeline Architecture Flow](assets/api-architecture.webp)

1. `load()` reads `data/jobs.json` (325 listings)
2. `normalize_city()`, `min_years()`, and `dedupe()` clean data and filter freshers
3. `search()` filters by `city` and `role_contains` and sorts newest first by `posted_on`
4. `GET /jobs?city=Pune&q=analyst` serves JSON via FastAPI

## Tests & API Verification

![Tests and API Verification](assets/test-preview.webp)

- **Fixed:** Case-insensitive city alias lookup (`normalize_city`), lower experience bound (`min_years`), and case/city-normalized deduplication (`dedupe`) in `jobfeed/feed.py` (`tests/` untouched).
- **Added:** `search()` sorted newest first by `posted_on`, FastAPI `GET /jobs` in `app.py`, `requirements.txt`, and `NOTES.md`.
- **Threw away:** External database, pagination, auth, fuzzy search ranking, frontend UI, and cloud hosting to stay within the 60-90 minute timebox.

## Run Locally

```bash
pip install -r requirements.txt
python -m pytest -v
uvicorn app:app --reload
```

See [NOTES.md](NOTES.md) for full notes.
