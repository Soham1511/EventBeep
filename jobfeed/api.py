"""WSGI entry point for the job feed."""
import json
import os
from pathlib import Path
from urllib.parse import parse_qs
from wsgiref.simple_server import make_server

from jobfeed.feed import load, search

JOBS = load(Path(__file__).resolve().parents[1] / "data" / "jobs.json")


def application(environ, start_response):
    headers = [("Content-Type", "application/json; charset=utf-8")]
    if environ["PATH_INFO"] != "/jobs":
        status, payload = "404 Not Found", {"error": "Route not found"}
    elif environ["REQUEST_METHOD"] != "GET":
        status, payload = "405 Method Not Allowed", {"error": "Use GET"}
        headers.append(("Allow", "GET"))
    else:
        query = parse_qs(environ.get("QUERY_STRING", ""))
        city = query.get("city", [None])[0]
        role = query.get("q", [None])[0]
        status, payload = "200 OK", search(JOBS, city=city, role_contains=role)

    body = json.dumps(payload).encode("utf-8")
    headers.append(("Content-Length", str(len(body))))
    start_response(status, headers)
    return [body]


if __name__ == "__main__":
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "8000"))
    with make_server(host, port, application) as server:
        print(f"Serving the job feed at http://{host}:{port}/jobs", flush=True)
        server.serve_forever()
