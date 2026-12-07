# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.


## Backend API

From the project directory, run:

```bash
python -m jobfeed.api
```

Then open `http://localhost:8000/jobs?city=Pune&q=analyst`.
The endpoint returns fresher jobs as JSON, newest first. It uses Python's
standard library and listens on port 8000.
