"""GET /jobs?city=Pune&q=analyst[&fresher_only=false]  ->  JSON, newest first."""
from fastapi import FastAPI
from fastapi.responses import RedirectResponse, Response
from jobfeed.feed import load, search

app = FastAPI(title="Fresher job feed")
JOBS = load()


@app.get("/", include_in_schema=False)
def root():
    # opening the bare link shows the API docs instead of a 404
    return RedirectResponse(url="/docs")


@app.get("/favicon.ico", include_in_schema=False)
def favicon():
    return Response(status_code=204)


@app.get("/jobs")
def jobs(city: str = None, q: str = None, fresher_only: bool = True):
    results = search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
    return {"count": len(results), "jobs": results}