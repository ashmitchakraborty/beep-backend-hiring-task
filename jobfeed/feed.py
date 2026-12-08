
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
    c = str(city or "").strip()
    return CITY_ALIASES.get(c.casefold(), c.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = str(experience or "").lower()

    if "fresher" in e or "intern" in e:
        return 0

    nums = re.findall(r"\d+", e)
    return min(map(int, nums)) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1


def dedupe(jobs):
    """Remove duplicate posts using company, title and city, ignoring case."""
    seen = set()
    out = []

    for j in jobs:
        k = (
            str(j.get("company", "")).strip().casefold(),
            str(j.get("title", "")).strip().casefold(),
            normalize_city(j.get("city", "")).casefold(),
        )

        if k not in seen:
            seen.add(k)
            out.append(j)

    return out


def fresher_feed(jobs):
    return [
        dict(j, city=normalize_city(j["city"]))
        for j in dedupe(jobs)
        if is_fresher(j)
    ]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Search jobs by city and job title."""

    # First, clean and prepare the jobs.
    if fresher_only:
        results = fresher_feed(jobs)
    else:
        results = [
            dict(j, city=normalize_city(j["city"]))
            for j in dedupe(jobs)
        ]

    # Filter by city, ignoring uppercase/lowercase differences.
    if city:
        wanted_city = normalize_city(city).casefold()
        results = [
            job for job in results
            if job["city"].casefold() == wanted_city
        ]

    # Search inside the job title.
    if role_contains:
        query = role_contains.strip().casefold()
        results = [
            job for job in results
            if query in job["title"].casefold()
        ]

    # Show newest jobs first.
    results.sort(
        key=lambda job: job.get("posted_on", ""),
        reverse=True
    )

    return results

