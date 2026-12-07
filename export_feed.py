"""Build web/feed.json for the frontend from the cleaned Python feed."""
import json
import os

from jobfeed.feed import load, search

jobs = search(load("data/jobs.json"))  # fresher-only, deduped, cities cleaned, newest first
os.makedirs("web", exist_ok=True)
with open("web/feed.json", "w", encoding="utf-8") as f:
    json.dump(jobs, f, indent=1, ensure_ascii=False)
print(f"Wrote {len(jobs)} jobs to web/feed.json")