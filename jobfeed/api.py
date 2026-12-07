"""Minimal standard-library HTTP API for the job feed.

Run from the project directory with: python -m jobfeed.api
"""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from .feed import load, search

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "jobs.json"


class JobFeedHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path != "/jobs":
            self.send_error(404, "Not found")
            return

        params = parse_qs(parsed.query)
        city = params.get("city", [None])[0]
        role_contains = params.get("q", [None])[0]
        jobs = search(load(DATA_PATH), city=city, role_contains=role_contains)

        body = json.dumps(jobs, ensure_ascii=False).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        # Keep the tiny demo server's output quiet.
        return


def main():
    server = HTTPServer(("0.0.0.0", 8000), JobFeedHandler)
    print("Job feed API listening at http://localhost:8000/jobs")
    server.serve_forever()


if __name__ == "__main__":
    main()
