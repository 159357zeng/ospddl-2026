#!/usr/bin/env bash
set -euo pipefail

SCENARIO="$1"
CASE="$2"
OUTPUT="$3"

python -m baseline.solve --scenario "$SCENARIO" --case "$CASE" --out "$OUTPUT"

