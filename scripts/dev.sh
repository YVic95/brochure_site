#!/usr/bin/env bash
# Dev mode in one command: FastAPI backend + Vite dev server (hot reload).
# Usage: ./scripts/dev.sh [port]   (default port: 8001)
set -euo pipefail

PORT="${1:-8001}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"

cleanup() {
  kill "$BACKEND_PID" "$FRONTEND_PID" 2>/dev/null || true
}
trap cleanup EXIT INT TERM

cd "$ROOT"

if [ ! -d frontend/node_modules ]; then
  echo "Installing frontend dependencies..."
  (cd frontend && npm install)
fi

echo "Starting backend on :$PORT..."
uvicorn backend.main:app --port "$PORT" &
BACKEND_PID=$!

echo "Starting frontend dev server (proxies /api to :$PORT)..."
(cd frontend && BACKEND_PORT="$PORT" npm run dev &)
FRONTEND_PID=$!

wait
