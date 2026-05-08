#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: run-search.sh \"query\"" >&2
  exit 1
fi

/home/nate/bin/ella-search "$*"
