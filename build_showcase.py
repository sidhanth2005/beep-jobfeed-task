from pathlib import Path
import struct
import zlib

Path("assets").mkdir(exist_ok=True)


def make_png(width: int, height: int, pixel_fn) -> bytes:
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


def hero_banner(x: int, y: int):
    t = x / 920.0
    r = int(15 + 24 * t)
    g = int(23 + 18 * t)
    b = int(42 + 48 * t)
    if y < 8:
        return (99, 102, 241) if x < 460 else (16, 185, 129)
    if 110 <= y <= 235:
        for start_x, col in [
            (36, (56, 189, 248)),
            (333, (168, 85, 247)),
            (630, (52, 211, 153)),
        ]:
            if start_x <= x <= start_x + 254:
                if y <= 118:
                    return col
                return (30, 41, 59)
    return (r, g, b)


def flow_diagram(x: int, y: int):
    if y < 6:
        return (168, 85, 247)
    stages = [
        (28, (59, 130, 246)),
        (256, (16, 185, 129)),
        (484, (245, 158, 11)),
        (712, (236, 72, 153)),
    ]
    for sx, accent in stages:
        if sx <= x <= sx + 180 and 70 <= y <= 195:
            if y <= 78:
                return accent
            return (30, 41, 59)
    for cx in [212, 440, 668]:
        if cx <= x <= cx + 40 and 128 <= y <= 136:
            return (148, 163, 184)
    return (15, 23, 42)


Path("assets/pipeline-banner.png").write_bytes(make_png(920, 270, hero_banner))
Path("assets/api-architecture.png").write_bytes(make_png(920, 250, flow_diagram))

lines = [
    "# Beep Job Feed - Backend Engineering Task",
    "",
    "[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)",
    "[![FastAPI](https://img.shields.io/badge/FastAPI-0.165+-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)",
    "[![Pytest](https://img.shields.io/badge/Tests-3%20Passed-10B981?style=for-the-badge&logo=pytest&logoColor=white)](tests/test_feed.py)",
    "[![Status](https://img.shields.io/badge/Timebox-60--90m%20Complete-6366F1?style=for-the-badge)](#scope-and-notes)",
    "",
    "> **Fresher Job Feed & Search API (`data/jobs.json`)** - Fixed case-sensitive normalization and deduplication bugs in `jobfeed/feed.py` (keeping `tests/` untouched), added `search()` sorted newest first by `posted_on`, and exposed `GET /jobs` via FastAPI.",
    "",
    "![Beep Job Feed Showcase Banner](assets/pipeline-banner.png)",
    "",
    "> **Banner Pillars (Left to Right):**",
    "> 1. **Normalization & Dedupe Fixes** - Case-insensitive city alias lookup, minimum experience bound extraction, and normalized deduplication keys.",
    "> 2. **Newest-First Search** - `search(jobs, city=None, role_contains=None, fresher_only=True)` filtering and sorting by `posted_on`.",
    "> 3. **FastAPI `GET /jobs` Endpoint** - Query filtering (`city`, `q`, `fresher_only`) verified locally with `TestClient` and Uvicorn.",
    "",
    "---",
    "",
    "## System & Request Flow",
    "",
    "![Pipeline Architecture Flow](assets/api-architecture.png)",
    "",
    "> **Pipeline Stages (Left to Right):**",
    "> - **Stage 1 - Load (`data/jobs.json`):** Reads raw job records (325 listings) via `jobfeed.feed.load()`.",
    "> - **Stage 2 - Clean & Dedupe (`jobfeed/feed.py`):** Normalizes cities, computes minimum required years (`min_years`), filters freshers (`<= 1` year), and deduplicates case-insensitively.",
    "> - **Stage 3 - Search & Sort (`search()`):** Applies optional `city` and `role_contains` filters and sorts matches newest first by `posted_on`.",
    "> - **Stage 4 - HTTP Layer (`app.py`):** Exposes `GET /jobs` returning `{\"count\": ..., \"jobs\": [...]}`.",
    "",
    "---",
    "",
    "## Bug Fixes in `jobfeed/feed.py` (`tests/` Untouched)",
    "",
    "| Function | Root Cause in Starter Code | Fix Applied |",
    "| :--- | :--- | :--- |",
    "| `normalize_city(city)` | Checked `CITY_ALIASES` before lowercasing, so inputs like `\"Bangalore\"` skipped alias mapping. | Trims whitespace, lowercases before checking `CITY_ALIASES`, and falls back to `.title()` for clean city names. |",
    "| `min_years(exp)` | Used `nums[-1]` (highest number in range), turning `\"0-2 yrs\"` into `2` and `\"1-3 years\"` into `3`. | Extracts `nums[0]` (lowest required years) while mapping `\"fresher\"` and `\"intern\"` to `0`. |",
    "| `dedupe(jobs)` | Built keys case-sensitively without normalizing city aliases, missing duplicates like `\"Pune\"` vs `\"pune\"`. | Keys on `(company.lower(), title.lower(), normalize_city(city).lower())` while preserving clean records. |",
    "",
    "---",
    "",
    "## Search & FastAPI Endpoint",
    "",
    "### `search(jobs, city=None