# Notes

- Broke: city aliases were case-sensitive ("Bangalore" missed the alias). Fixed by lowercasing before lookup.
- Broke: min_years took the last number ("0-2 yrs" → 2), hiding 64 raw fresher posts. Now takes the smallest.
- Broke: dedupe was case-sensitive and missed ?utm tracking links. Now uses lowercased company/title, normalized city and clean URL.
- Found (not in tests): fresher_feed deduped before filtering, so a senior copy could hide its fresher twin. Now filters first: 164 → 176 jobs.
- Changed: added pytest.ini so plain `pytest -q` works; added search() (normalized city, case-insensitive title, newest first).
- Frontend: web/index.html, mobile page with search + city dropdown; export_feed.py writes web/feed.json from search(). Live: https://job-feed-starter-web.vercel.app/
- Threw away: scrollable city chips, too much scrolling on phones; replaced with a native dropdown beside the search box.
- Limits: no HTTP /jobs endpoint (I did the frontend track); feed.json is a snapshot, so rerun export_feed.py when data changes.
- Limits: 17 "Senior…" titles in the feed carry fresher-level experience, and "1-3 years" counts as fresher (it accepts 1 year); kept as the data says, not guessed.
