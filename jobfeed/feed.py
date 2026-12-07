"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip()
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def clean_url(url):
    """Drop tracking params like ?utm_source=feed so the same page matches."""
    return url.split("?")[0].rstrip("/").lower()

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city, or same link)."""
    seen_keys, seen_urls, out = set(), set(), []
    for j in jobs:
        k = (j["company"].strip().lower(), j["title"].strip().lower(), normalize_city(j["city"]))
        u = clean_url(j.get("url", ""))
        if k in seen_keys or (u and u in seen_urls):
            continue
        seen_keys.add(k)
        if u:
            seen_urls.add(u)
        out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe([j for j in jobs if is_fresher(j)])]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city and title text. Returns a cleaned list, newest first."""
    pool = [j for j in jobs if is_fresher(j)] if fresher_only else list(jobs)
    out = [dict(j, city=normalize_city(j["city"])) for j in dedupe(pool)]
    if city:
        want = normalize_city(city)
        out = [j for j in out if j["city"] == want]
    if role_contains:
        q = role_contains.strip().lower()
        out = [j for j in out if q in j["title"].lower()]
    return sorted(out, key=lambda j: j.get("posted_on", ""), reverse=True)