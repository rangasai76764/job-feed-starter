# NOTES

- Broke: `min_years` took the LAST number, so "0-2 yrs"->2 and "1-3 years"->3 and freshers were dropped. Now takes the first number.
- Broke: `normalize_city` alias lookup was case-sensitive ("bangalore" worked, "Bangalore"/"PUNE" didn't). Now lower-cases before lookup.
- Broke: `dedupe` compared raw strings, so "Data Analyst"/"DATA ANALYST" and "Pune"/"pune" stayed duplicates. Key is now lower-cased, whitespace-trimmed, city-normalised. URL is not in the key, so utm params don't matter. (325 posts -> 231 unique.)
- Added: `search(jobs, city, role_contains, fresher_only=True)` in feed.py (normalises city, title substring match, newest first) and `app.py` (FastAPI, `GET /jobs?city=Pune&q=analyst`). Added tests/test_search.py; original tests untouched.
- Threw away: nothing significant; I kept the starter's function names and structure and only changed their logic.
- Deployed (Render free tier): https://job-feed-starter-4lxk.onrender.com/ and API https://job-feed-starter-4lxk.onrender.com/jobs?city=Pune&q=analyst (first request may take ~30-60s to wake up).
- Frontend (extra): mobile-first page at the site root (frontend/index.html, plain JS, calls /jobs); one codebase serves both tracks. Not tested on real phones, only in a desktop browser.
- Known limits: `q` searches title only (not company); no pagination; hidden-test behaviour unverified; "Delhi" -> "New Delhi" and "Navi Mumbai" -> "Mumbai" follow the starter's alias map and I didn't question them.
