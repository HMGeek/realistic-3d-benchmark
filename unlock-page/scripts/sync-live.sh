#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/../.." && pwd)"
LIVE_DIR="$ROOT_DIR/unlock-page/public/live"

for group in A B C D E F G H; do
  mkdir -p "$LIVE_DIR/$group"
  cp "$ROOT_DIR/runs/$group/index.html" "$LIVE_DIR/$group/index.html"
done

echo "Synced runs/{A..H}/index.html -> unlock-page/public/live/{A..H}/index.html"
