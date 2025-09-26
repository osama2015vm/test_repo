#!/usr/bin/env bash
set -euo pipefail

if [ $# -lt 2 ]; then
  echo "Usage: $0 <github-username-or-org> <repo-name>"
  exit 1
fi

OWNER="$1"
REPO="$2"

if ! command -v gh >/dev/null 2>&1; then
  echo "gh CLI not found. Install from https://cli.github.com/"
  exit 1
fi

# Ensure authenticated
gh auth status || gh auth login

# Create issues from JSON
jq -c '.[]' scripts/issues.json | while read -r issue; do
  title=$(echo "$issue" | jq -r '.title')
  body=$(echo "$issue" | jq -r '.body')
  labels=$(echo "$issue" | jq -r '.labels | join(",")')
  gh issue create --title "$title" --body "$body" --label "$labels" --repo "$OWNER/$REPO"
done

echo "Created issues in $OWNER/$REPO"