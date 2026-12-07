"""Minimal standard-library HTTP API for the job feed."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from jobfeed.feed import load, search

BASE_DIR = Path(__file__).resolve().parent
JOBS = load(BASE_DIR / "data" / "jobs.json")


class JobHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path != "/jobs":
            self.send_error(404, "Not found")
            return
        params = parse_qs(parsed.query)
        city = params.get("city", [None])[0]
        query = params.get("q", [None])[0]
        jobs = search(JOBS, city=city, role_contains=query, fresher_only=True)
        body = json.dumps(jobs, ensure_ascii=False).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        # Keep the console output concise while retaining normal HTTP behavior.
        super().log_message(format, *args)


if __name__ == "__main__":
    print("Job feed API: http://127.0.0.1:8000/jobs")
    HTTPServer(("0.0.0.0", 8000), JobHandler).serve_forever()
