#!/usr/bin/env bash
# Production in one command: build the frontend, serve dist/ + API with uvicorn.
# Usage: ./scripts/prod.sh [port]   (default port: 8000, workers via $WORKERS, default 4)
set -euo pipefail

PORT="${1:-8000}"
WORKERS="${WORKERS:-4}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"

cd "$ROOT"

if [ ! -d frontend/node_modules ]; then
  echo "Installing frontend dependencies..."
  (cd frontend && npm install)
fi

echo "Building frontend..."
(cd frontend && npm run build)

echo "Starting production server on 0.0.0.0:$PORT ($WORKERS workers)..."
exec uvicorn backend.main:app --host 0.0.0.0 --port "$PORT" --workers "$WORKERS"
