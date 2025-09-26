#!/usr/bin/env python3
import os, sys, json, requests

if len(sys.argv) < 3:
    print("Usage: create_issues_rest.py <owner> <repo>")
    sys.exit(1)

owner, repo = sys.argv[1], sys.argv[2]
token = os.getenv("GITHUB_TOKEN")
if not token:
    print("GITHUB_TOKEN env var is required.")
    sys.exit(1)

with open("scripts/issues.json") as f:
    issues = json.load(f)

session = requests.Session()
session.headers.update({
    "Accept": "application/vnd.github+json",
    "Authorization": f"Bearer {token}"
})

api = f"https://api.github.com/repos/{owner}/{repo}/issues"

for i, issue in enumerate(issues, 1):
    payload = {
        "title": issue["title"],
        "body": issue["body"],
        "labels": issue.get("labels", [])
    }
    r = session.post(api, json=payload, timeout=30)
    if r.status_code >= 300:
        print(f"[{i}] Failed: {r.status_code} {r.text}")
    else:
        url = r.json().get("html_url")
        print(f"[{i}] Created: {url}")