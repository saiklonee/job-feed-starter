# Notes

- Broke: city aliases were case-sensitive ("Bangalore" missed the alias). Fixed by lowercasing before lookup.
- Broke: min_years took the last number ("0-2 yrs" → 2), hiding 64 fresher posts. Now takes the smallest.
- Broke: dedupe was case-sensitive and missed ?utm tracking links. Now uses lowercased company/title, normalized city and clean URL.
- Found (not in tests): fresher_feed deduped before filtering, so a senior copy could hide the fresher one (12 jobs lost). Now filters first: 164 → 176 jobs.
- Changed: added pytest.ini (pythonpath = .) so plain `pytest -q` from the README works without import errors.
- Added: search() filters by normalized city + case-insensitive title text, newest first; reused by the frontend.
