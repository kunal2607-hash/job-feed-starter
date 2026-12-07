"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter."""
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
    """Normalize city names and aliases without regard to input casing."""
    c = " ".join(city.strip().split())
    return CITY_ALIASES.get(c.casefold(), c.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return int(nums[0]) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1


def dedupe(jobs):
    """Remove repeated posts by company + title + city, case-insensitively."""
    seen, out = set(), []
    for j in jobs:
        key = tuple(
            " ".join(str(j[field]).split()).casefold()
            for field in ("company", "title", "city")
        )
        if key not in seen:
            seen.add(key)
            out.append(j)
    return out


def fresher_feed(jobs):
    return [
        dict(j, city=normalize_city(j["city"]))
        for j in dedupe(jobs)
        if is_fresher(j)
    ]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city and title substring; newest posts appear first."""
    results = fresher_feed(jobs) if fresher_only else [
        dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)
    ]
    if city:
        wanted_city = normalize_city(city).casefold()
        results = [j for j in results if j["city"].casefold() == wanted_city]
    if role_contains:
        needle = role_contains.strip().casefold()
        results = [j for j in results if needle in j["title"].casefold()]
    return sorted(results, key=lambda j: j.get("posted_on", ""), reverse=True)
