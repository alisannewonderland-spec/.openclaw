#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: run-drive-search.sh \"query\"" >&2
  exit 1
fi

/home/nate/bin/ella-drive-search "$*"
