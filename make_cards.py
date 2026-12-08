from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

Path("assets").mkdir(exist_ok=True)


def get_font(size: int, bold: bool = False):
    candidates = [
        "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def make_banner():
    img = Image.new("RGB", (920, 270), (15, 23, 42))
    draw = ImageDraw.Draw(img)

    title_font = get_font(26, bold=True)
    sub_font = get_font(15, bold=False)
    head_font = get_font(17, bold=True)
    body_font = get_font(14, bold=False)

    draw.rectangle([0, 0, 920, 8], fill=(99, 102, 241))
    draw.text((36, 26), "Beep Job Feed - Backend Engineering Task", fill=(248, 250, 252), font=title_font)
    draw.text((36, 62), "325 job posts in data/jobs.json  |  Python + FastAPI  |  tests/ untouched", fill=(148, 163, 184), font=sub_font)

    cards = [
        (36, (56, 189, 248), "1. Bug Fixes", ["normalize_city case-insensitive", "min_years uses lowest bound", "dedupe normalizes city/case"]),
        (333, (168, 85, 247), "2. search() API", ["city & role_contains filters", "fresher_only toggle", "sorted newest first by date"]),
        (630, (52, 211, 153), "3. GET /jobs", ["FastAPI + Uvicorn app.py", "Query: ?city=Pune&q=analyst", "Verified locally with pytest"]),
    ]

    for x0, accent, heading, lines in cards:
        x1 = x0 + 254
        draw.rectangle([x0, 102, x1, 242], fill=(30, 41, 59), outline=(51, 65, 85), width=1)
        draw.rectangle([x0, 102, x1, 108], fill=accent)
        draw.text((x0 + 16, 120), heading, fill=(248, 250, 252), font=head_font)
        y = 152
        for line in lines:
            draw.text((x0 + 16, y), f"- {line}", fill=(203, 213, 225), font=body_font)
            y += 26

    img.save("assets/pipeline-banner.png")


def make_architecture():
    img = Image.new("RGB", (920, 230), (15, 23, 42))
    draw = ImageDraw.Draw(img)

    title_font = get_font(22, bold=True)
    head_font = get_font(15, bold=True)
    body_font = get_font(13, bold=False)

    draw.rectangle([0, 0, 920, 6], fill=(168, 85, 247))
    draw.text((32, 22), "Data & Request Pipeline", fill=(248, 250, 252), font=title_font)

    steps = [
        (28, (59, 130, 246), "1. Load JSON", ["data/jobs.json", "325 listings"]),
        (256, (16, 185, 129), "2. Clean & Dedupe", ["City & exp rules", "Fresher filter"]),
        (484, (245, 158, 11), "3. search()", ["City + role match", "Newest posted_on"]),
        (712, (236, 72, 153), "4. GET /jobs", ["FastAPI JSON", "count + jobs"]),
    ]

    for idx, (x0, accent, heading, lines) in enumerate(steps):
        x1 = x0 + 180
        draw.rectangle([x0, 66, x1, 196], fill=(30, 41, 59), outline=(51, 65, 85), width=1)
        draw.rectangle([x0, 66, x1, 72], fill=accent)
        draw.text((x0 + 14, 86), heading, fill=(248, 250, 252), font=head_font)
        y = 122
        for line in lines:
            draw.text((x0 + 14, y), line, fill=(203, 213, 225), font=body_font)
            y += 26
        if idx < len(steps) - 1:
            draw.rectangle([x1 + 6, 128, x1 + 34, 134], fill=(148, 163, 184))

    img.save("assets/api-architecture.png")


def make_verification():
    img = Image.new("RGB", (920, 210), (15, 23, 42))
    draw = ImageDraw.Draw(img)

    title_font = get_font(22, bold=True)
    mono_font = get_font(15, bold=False)
    badge_font = get_font(14, bold=True)

    draw.rectangle([0, 0, 920, 6], fill=(16, 185, 129))
    draw.text((32, 22), "Local Verification & Scope", fill=(248, 250, 252), font=title_font)

    draw.rectangle([32, 66, 888, 178], fill=(30, 41, 59), outline=(51, 65, 85), width=1)
    draw.text((52, 84), "python -m pytest -v   ->   3 passed (tests/ untouched)", fill=(110, 231, 183), font=mono_font)
    draw.text((52, 114), "GET /jobs?city=Pune&q=analyst   ->   sorted newest first by posted_on", fill=(125, 211, 252), font=mono_font)
    draw.text((52, 144), "Skipped: DB, pagination, auth, fuzzy search, frontend UI, cloud deploy (60-90m window)", fill=(203, 213, 225), font=body_font if "body_font" in locals() else mono_font)

    img.save("assets/test-preview.png")


make_banner()
make_architecture()
make_verification()
print("Created PNG cards with text in assets/")