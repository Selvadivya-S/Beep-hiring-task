# Beep job feed — Backend track

A small Python job feed containing 325 fictional job posts. The feed normalizes city names, identifies fresher-friendly roles, removes duplicates, and supports filtering.

## Run tests

```bash
python -m pip install pytest
python -m pytest -q
```

## Run the API

No third-party web framework is required; the API uses Python's standard library.

```bash
python app.py
```

Open `http://127.0.0.1:8000/jobs` or filter with `http://127.0.0.1:8000/jobs?city=Pune&q=analyst`.

The endpoint returns fresher-friendly jobs as JSON, sorted newest first. `city` is optional and `q` searches job titles case-insensitively.
