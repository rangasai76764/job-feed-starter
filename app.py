"""Fresher job feed.
GET /      -> mobile-first page (city filter + search box), uses /jobs
GET /jobs  -> JSON, newest first: /jobs?city=Pune&q=analyst[&fresher_only=false]
GET /docs  -> interactive API docs
"""
import os
from fastapi import FastAPI
from fastapi.responses import FileResponse, Response
from jobfeed.feed import load, search

app = FastAPI(title="Fresher job feed")
JOBS = load()
PAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "frontend", "index.html")


@app.api_route("/", methods=["GET", "HEAD"], include_in_schema=False)
def home():
    return FileResponse(PAGE)


@app.get("/favicon.ico", include_in_schema=False)
def favicon():
    return Response(status_code=204)


@app.get("/jobs")
def jobs(city: str = None, q: str = None, fresher_only: bool = True):
    results = search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
    return {"count": len(results), "jobs": results}