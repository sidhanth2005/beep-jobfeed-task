from pathlib import Path
import struct
import zlib

Path("assets").mkdir(exist_ok=True)


def make_png(width: int, height: int, pixel_fn) -> bytes:
    """Create a valid RGB PNG without external libraries."""
    raw = bytearray()
    for y in range(height):
        raw.append(0)
        for x in range(width):
            r, g, b = pixel_fn(x, y)
            raw.extend((r, g, b))

    def chunk(tag: bytes, data: bytes) -> bytes:
        crc = zlib.crc32(tag + data) & 0xFFFFFFFF
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", crc)

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    idat = zlib.compress(bytes(raw), level=6)
    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", ihdr)
        + chunk(b"IDAT", idat)
        + chunk(b"IEND", b"")
    )


def banner_pixel(x: int, y: int):
    if y < 10:
        return (56, 189, 248) if x < 306 else ((167, 139, 250) if x < 613 else (251, 191, 36))
    if 120 <= y <= 245:
        if 40 <= x <= 290:
            return (16, 185, 129) if y > 205 else (30, 41, 59)
        if 335 <= x <= 585:
            return (139, 92, 246) if y > 205 else (30, 41, 59)
        if 630 <= x <= 880:
            return (245, 158, 11) if y > 205 else (30, 41, 59)
    return (15, 23, 42)


Path("assets/overview.png").write_bytes(make_png(920, 280, banner_pixel))

readme = """# Beep Job Feed — Backend Engineering Task

> Clean fresher job feed pipeline built on `data/jobs.json` (325 job records) in Python and FastAPI, with all starter tests passing (`tests/` untouched), `search()` sorted newest first, and a `GET /jobs` HTTP endpoint.

![Beep Job Feed Visual Banner](assets/overview.png)

> **Visual Legend (left to right):**
> - **Left card (emerald bar):** 3 starter bugs fixed in `jobfeed/feed.py` (`tests/` untouched, `pytest` passing)
> - **Middle card (violet bar):** `search(jobs, city=None, role_contains=None, fresher_only=True)` sorted newest first by `posted_on`
> - **Right card (amber bar):** FastAPI endpoint `GET /jobs?city=Pune&q=analyst` in `app.py`

---

## 1. What Was Broken & How It Was Fixed

The starter code in `jobfeed/feed.py` failed three unit tests in `tests/test_feed.py`:

* **Case-sensitive city normalization (`normalize_city`)**
  * **Bug:** Looked up raw/stripped `city` directly in `CITY_ALIASES` (which uses lowercase keys like `"bangalore"`), so `"Bangalore"` fell back to `"Bangalore"` instead of `"Bengaluru"`.
  * **Fix:** Normalized whitespace and lowercased before checking `CITY_ALIASES`, falling back to `.title()` for standard city names like `"PUNE"` -> `"Pune"`.
* **Wrong experience bound (`min_years`)**
  * **Bug:** Used `nums[-1]` (the maximum number in an experience string), turning `"0-2 yrs"` into `2` and `"1-3 years"` into `3`, which excluded valid fresher listings (`<= 1` year).
  * **Fix:** Used `nums[0]` (the lowest required years) while keeping `"fresher"` and `"intern"` mapped to `0`.
* **Case-sensitive deduplication (`dedupe`)**
  * **Bug:** Deduplicated using `(j["company"], j["title"], j["city"])` directly, treating `"Pune"` and `"pune"` (or alias variants) as separate posts.
  * **Fix:** Normalized `company`, `title`, and `normalize_city(city)` case-insensitively when building the deduplication key.

---

## 2. Search Function & HTTP Endpoint

### `search(jobs, city=None, role_contains=None, fresher_only=True)` in `jobfeed/feed.py`
* Starts from `fresher_feed(jobs)` when `fresher_only=True`, or deduplicated city-normalized jobs when `fresher_only=False`.
* Filters by normalized `city` (case-insensitive) when provided.
* Filters by `role_contains` (case-insensitive substring match against `title` or `company`) when provided.
* Sorts matching jobs **newest first** using `posted_on` (`reverse=True`).

### `GET /jobs` in `app.py`
* Built with **FastAPI** and served via **Uvicorn**.
* Accepts query parameters `city`, `q` (mapped to `role_contains`), and `fresher_only` (default `True`).
* Example request:

```text
GET /jobs?city=Pune&q=analyst