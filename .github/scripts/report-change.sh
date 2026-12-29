#!/usr/bin/env bash
# Put a report of a changed specification in an issue. Usage: report-change.sh report.md
#
# The same change is reported once, even if its issue was closed. A new change updates the
# issue that is open, if there is one.
set -euo pipefail

report=$1
label=specification-change
title="The SIF AU specification changed"
fingerprint=$(grep -o 'fingerprint: [0-9a-f]\{64\}' "$report" | tail -n 1)

gh label create "$label" --color D93F0B --description "$title" --force
issues=$(gh issue list --label "$label" --state all --limit 100 --json number,state,body)

if jq --exit-status --arg f "$fingerprint" 'any(.[]; .body | contains($f))' <<< "$issues"; then
  echo "already reported"
  exit 0
fi
open=$(jq --raw-output '[.[] | select(.state == "OPEN") | .number] | first // empty' <<< "$issues")
if [[ -n $open ]]; then
  gh issue edit "$open" --body-file "$report"
  gh issue comment "$open" --body "The specification changed again. The description is up to date."
else
  gh issue create --title "$title" --label "$label" --body-file "$report"
fi
