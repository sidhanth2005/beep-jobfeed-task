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
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    if not city:
        return ""
    cleaned = re.sub(r"\s+", " ", city.strip())
    lowered = cleaned.lower()
    if lowered in CITY_ALIASES:
        return CITY_ALIASES[lowered]
    return cleaned.title()


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    if not experience:
        return None
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return int(nums[0]) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job.get("experience", ""))
    return y is not None and y <= 1


def dedupe(jobs):
    """Remove the same post listed twice (same company + title + normalized city)."""
    seen, out = set(), []
    for j in jobs:
        company = (j.get("company") or "").strip().lower()
        title = (j.get("title") or "").strip().lower()
        city = normalize_city(j.get("city") or "").lower()
        key = (company, title, city)
        if key not in seen:
            seen.add(key)
            out.append(j)
    return out


def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter and search jobs, returning matches sorted newest first."""
    base = fresher_feed(jobs) if fresher_only else [dict(j, city=normalize_city(j.get("city", ""))) for j in dedupe(jobs)]

    target_city = normalize_city(city).lower() if city and city.strip() else None
    needle = role_contains.strip().lower() if role_contains and role_contains.strip() else None

    results = []
    for job in base:
        job_city = normalize_city(job.get("city", "")).lower()
        if target_city and job_city != target_city:
            continue

        if needle:
            title = (job.get("title") or "").lower()
            company = (job.get("company") or "").lower()
            if needle not in title and needle not in company:
                continue

        results.append(job)

    results.sort(key=lambda j: j.get("posted_on") or "", reverse=True)
    return results