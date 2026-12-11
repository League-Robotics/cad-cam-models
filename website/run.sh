#!/bin/bash
# Build the site and run it in Docker on this Mac: http://127.0.0.1:8782
# Usage: bash website/run.sh
set -e
cd "$(dirname "$0")"
uv run -q build.py
docker compose -p 3d-site-local up -d --build --quiet-pull
curl -fsS --retry 10 --retry-delay 1 --retry-all-errors http://127.0.0.1:8782/healthz > /dev/null
echo "http://127.0.0.1:8782/ serves $(curl -fsS http://127.0.0.1:8782/version.json)"
