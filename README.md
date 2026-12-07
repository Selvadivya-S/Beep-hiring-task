# Beep Job Feed | Backend Engineering

A lightweight Python API designed to simplify fresher job discovery through reliable data processing, intelligent filtering, and keyword-based search.

Built around 325 fictional job listings as part of the Beep Engineering Hiring Task.

## Key Features
- City normalization with case-insensitive alias handling.
- Experience parsing and fresher-friendly job identification.
- Duplicate detection and URL normalization.
- City-based filtering and keyword-driven job search.
- JSON responses with newest-first sorting.

## Tech Stack
Python · JSON · Pytest · Python Standard Library

## Getting Started

**Install and test**
```bash
python -m pip install pytest
python -m pytest -q
```

**Start the API**
```bash
python app.py
```

**API:** `http://127.0.0.1:8000/jobs`

**Search example:** `/jobs?city=Pune&q=analyst`

## Engineering Focus
Reusable search logic, consistent data handling, minimal dependencies, and maintainable backend design.

*Beep Engineering Hiring Task | Backend Track*