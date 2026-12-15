#!/usr/bin/env python3
"""Collect GitHub repository traffic views for all owner repositories.

GitHub only keeps traffic for the last 14 days, so this script merges the
daily breakdown into data/repo-views.json (newest value wins per date) and
renders profile/repo-views.svg with the accumulated total. Run daily from
GitHub Actions; the first run captures the current 14-day window as the base.

Requires TRAFFIC_TOKEN: a fine-grained PAT with Administration: read-only
(or a classic PAT with repo scope). The profile repository itself is
excluded because profile visits are counted separately.
"""

import json
import os
import sys
import urllib.request
from pathlib import Path

OWNER = "aozora-kenzu"
EXCLUDE = {"aozora-kenzu"}  # the profile repo; counted by the profile counter
API = "https://api.github.com"
ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "repo-views.json"
BADGE_FILE = ROOT / "profile" / "repo-views.svg"


def fetch_json(path, token):
    req = urllib.request.Request(
        API + path,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "repo-views-collector",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def list_repos(token):
    repos = []
    page = 1
    while True:
        batch = fetch_json(f"/users/{OWNER}/repos?per_page=100&type=owner&page={page}", token)
        if not batch:
            break
        repos.extend(batch)
        page += 1
    return [r["name"] for r in repos if r["name"] not in EXCLUDE]


def merge_views(data, repo, payload):
    days = data.setdefault(repo, {})
    for entry in payload.get("views", []):
        date = entry["timestamp"][:10]
        days[date] = {"count": entry["count"], "uniques": entry["uniques"]}
    return data


def total_views(data):
    return sum(day["count"] for repo in data.values() for day in repo.values())


def render_badge(total):
    text = f"Repo views: {total}"
    text_w = int(len(text) * 6.4) + 1
    width = 5 + 14 + 4 + text_w + 5
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="20" '
        f'role="img" aria-label="{text}"><title>{text}</title>'
        f'<rect width="{width}" height="20" fill="#0d1117"/>'
        '<g transform="translate(5,3)" fill="none" stroke="#fff" stroke-width="1.3">'
        '<path d="M1 3.2A1.2 1.2 0 0 1 2.2 2h3l1.6 2H11.8A1.2 1.2 0 0 1 13 5.2v5.6a1.2 1.2 0 0 1-1.2 1.2H2.2A1.2 1.2 0 0 1 1 10.8z"/>'
        "</g>"
        f'<text x="{5 + 14 + 4 + text_w / 2}" y="14" fill="#fff" text-anchor="middle" '
        f'font-family="Verdana,Geneva,DejaVu Sans,sans-serif" font-size="11" '
        f'textLength="{text_w}" lengthAdjust="spacingAndGlyphs">{text}</text></svg>'
    )


def main():
    token = os.environ.get("TRAFFIC_TOKEN", "")
    if not token:
        sys.exit("TRAFFIC_TOKEN is not set")
    data = {}
    if DATA_FILE.exists():
        data = json.loads(DATA_FILE.read_text())
    failures = []
    for repo in list_repos(token):
        try:
            payload = fetch_json(f"/repos/{OWNER}/{repo}/traffic/views?per=day", token)
        except Exception as exc:  # keep collecting the rest
            failures.append(f"{repo}: {exc}")
            continue
        merge_views(data, repo, payload)
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    DATA_FILE.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
    total = total_views(data)
    BADGE_FILE.parent.mkdir(parents=True, exist_ok=True)
    BADGE_FILE.write_text(render_badge(total))
    print(f"repos={len(data)} total_views={total}")
    for failure in failures:
        print(f"warning: {failure}", file=sys.stderr)


if __name__ == "__main__":
    main()
