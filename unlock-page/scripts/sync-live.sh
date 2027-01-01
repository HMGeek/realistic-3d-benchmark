#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/../.." && pwd)"
LIVE_DIR="$ROOT_DIR/unlock-page/public/live"

for group in A B C D E; do
  mkdir -p "$LIVE_DIR/$group"
  cp "$ROOT_DIR/runs/$group/index.html" "$LIVE_DIR/$group/index.html"
done

echo "Synced runs/{A..E}/index.html -> unlock-page/public/live/{A..E}/index.html"
