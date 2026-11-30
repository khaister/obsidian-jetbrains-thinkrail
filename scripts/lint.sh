#!/usr/bin/env bash
# Fail on the warnings Obsidian's theme review reports. The config is stylelint-config-obsidianmd:
# its Obsidian rules are warnings, while the inherited stylelint-config-standard style rules are
# errors the review ignores, so a plain `stylelint` exit code would fail on cosmetic noise.
set -euo pipefail
cd "$(dirname "$0")/.."

report=$(npx stylelint theme.css --formatter json 2>&1 >/dev/null || true)
count=$(jq '[.[].warnings[] | select(.severity == "warning")] | length' <<<"$report")

if [ "$count" -gt 0 ]; then
  jq -r '.[].warnings[] | select(.severity == "warning") | "theme.css:\(.line):\(.column) \(.rule): \(.text)"' <<<"$report"
  echo "Obsidian review lint: $count warning(s)" >&2
  exit 1
fi
echo "Obsidian review lint: clean"
