# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.

- Tests: `pip install -r requirements.txt && python -m pytest -q` (all pass)
- Run: `uvicorn app:app --reload`
- Page: `/` (city filter + search box)
- API: `GET /jobs?city=Pune&q=analyst[&fresher_only=false]` returns JSON, newest first
- Live: https://job-feed-starter-4lxk.onrender.com/

See `ISSUE.md` for the task and `NOTES.md` for what broke and what changed.
