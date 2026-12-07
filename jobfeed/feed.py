"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json
import re
from datetime import date, datetime
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}

_TRACKING_PARAMS = {"fbclid", "gclid", "ref", "source"}


def load(path="data/jobs.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    """Normalize city casing and common aliases."""
    if city is None:
        return ""
    c = " ".join(str(city).strip().split())
    if not c:
        return ""
    return CITY_ALIASES.get(c.casefold(), c.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = str(experience or "").lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+(?:\.\d+)?", e)
    return min((float(n) for n in nums), default=None)


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job.get("experience", ""))
    return y is not None and y <= 1


def _canonical_url(url):
    """Remove query/fragment tracking noise for stable duplicate identity."""
    if not url:
        return ""
    parts = urlsplit(str(url).strip())
    query = [(k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True)
             if not k.casefold().startswith("utm_") and k.casefold() not in _TRACKING_PARAMS]
    return urlunsplit((parts.scheme.casefold(), parts.netloc.casefold(),
                       parts.path.rstrip("/"), urlencode(sorted(query)), ""))


def dedupe(jobs):
    """Remove duplicate posts, ignoring case and URL tracking parameters."""
    seen, out = set(), []
    for j in jobs:
        company = str(j.get("company", "")).strip().casefold()
        title = str(j.get("title", "")).strip().casefold()
        city = normalize_city(j.get("city", "")).casefold()
        # Company/title/city define a listing; canonical URL is a stable fallback
        # when one or more descriptive fields are missing.
        if company and title and city:
            key = (company, title, city)
        else:
            key = (company, title, city, _canonical_url(j.get("url")))
        if key not in seen:
            seen.add(key)
            out.append(j)
    return out


def _posted_key(job):
    value = job.get("posted_on") or job.get("date") or ""
    try:
        return date.fromisoformat(str(value)[:10]).toordinal()
    except (TypeError, ValueError):
        try:
            return datetime.fromisoformat(str(value).replace("Z", "+00:00")).timestamp()
        except (TypeError, ValueError):
            return 0


def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j.get("city", "")))
            for j in dedupe(jobs) if is_fresher(j)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city and role text, returning newest posts first."""
    results = fresher_feed(jobs) if fresher_only else [
        dict(j, city=normalize_city(j.get("city", ""))) for j in dedupe(jobs)
    ]
    if city:
        wanted_city = normalize_city(city).casefold()
        results = [j for j in results if normalize_city(j.get("city", "")).casefold() == wanted_city]
    if role_contains:
        needle = str(role_contains).strip().casefold()
        results = [j for j in results if needle in str(j.get("title", "")).casefold()]
    return sorted(results, key=_posted_key, reverse=True)
