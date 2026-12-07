# NOTES
- Broke: `min_years` took the LAST number, so "0-2 yrs"->2 and "1-3 years"->3 and freshers were dropped. Now takes the first number.
- Broke: `normalize_city` alias lookup was case-sensitive ("bangalore" worked, "Bangalore"/"PUNE" didn't). Now lower-cases before lookup.
- Broke: `dedupe` compared raw strings, so "Data Analyst"/"DATA ANALYST" and "Pune"/"pune" stayed duplicates. Key is now lower-cased, whitespace-trimmed, city-normalised. URL is not in the key, so utm params don't matter. (325 posts -> 231 unique.)
- Added: `search(jobs, city, role_contains, fresher_only=True)` in feed.py (normalises city, title substring match, newest first) and `app.py` (FastAPI, `GET /jobs?city=Pune&q=analyst`). Added tests/test_search.py; original tests untouched.
- Threw away: a separate URL-stripping step for dedupe (unneeded), and a frontend track (did backend only).
- Not done: deployment; `q` searches title only (not company); no pagination; "Delhi" -> "New Delhi" and "Navi Mumbai" -> "Mumbai" follow the existing alias map, I didn't question it.
