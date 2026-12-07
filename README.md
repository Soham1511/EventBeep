# Beep job feed

Backend track for the Beep engineering task. The bundled dataset contains 325 fictional job posts.

## Run the tests

From the repository root, using Python 3.10 or later:

```sh
python -m pip install pytest
python -m pytest -q
```

## Run the API

The API uses the Python standard library and requires no runtime installation.

```sh
python -m jobfeed.api
```

Open `http://127.0.0.1:8000/jobs?city=Pune&q=analyst` or run:

```sh
curl "http://127.0.0.1:8000/jobs?city=Pune&q=analyst"
```

Both filters are optional. City matching accepts aliases and ignores casing. The
`q` parameter matches a case-insensitive substring in the job title. The API
returns a JSON array of jobs that accept zero or one year of experience, newest
first. An empty search result returns `[]`.

Call `jobfeed.feed.search(..., fresher_only=False)` from Python to include jobs
at every experience level. When matching posts share the same company, title,
and normalized city, search keeps the newest posting.

For hosted deployment with a production WSGI server, use
`jobfeed.api:application` as the entry point. The built-in server is for local
development.
