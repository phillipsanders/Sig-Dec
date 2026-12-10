#!/bin/sh
# Rebuild the five versions from the single source and fail if parity or isolation breaks (R4.6, R4.7).
set -e
cd "$(dirname "$0")"
python3 scripts/generate_versions.py
python3 scripts/check_briefs.py
