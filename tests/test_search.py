from jobfeed.feed import load, search

JOBS = load()

def test_search_pune_analyst_sorted():
    r = search(JOBS, city="pune", role_contains="ANALYST")
    assert all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in r)
    d = [j["posted_on"] for j in r]
    assert d == sorted(d, reverse=True)

def test_fresher_only_flag():
    assert len(search(JOBS, fresher_only=False)) > len(search(JOBS))
