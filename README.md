# Brochure Site

Brochure site: a Vue 3 + Vite frontend served by a FastAPI backend.

## Layout

- `frontend/` — Vite + Vue 3 (plain JS, no TS/router/Pinia). `src/App.vue`,
  `src/components/Navbar.vue`, `src/components/Hero.vue`, all scoped CSS.
- `backend/` — FastAPI stub. Serves the built frontend and exposes
  `GET /api/health` → `{"status": "ok"}`.

## Prerequisites

- Node 20+ / npm
- Python 3.9+ with FastAPI + uvicorn (`pip install -r backend/requirements.txt`)

## Frontend dev

One command (backend on `:8001` + Vite with hot reload on `:5173`):

```bash
./scripts/dev.sh        # backend on :8001
./scripts/dev.sh 8002   # or any free port
```

`scripts/dev.sh` installs frontend deps if missing, boots uvicorn, and starts
`npm run dev` with the `/api` proxy pointed at the backend port.
`Ctrl+C` stops both. Manual equivalent:

```bash
uvicorn backend.main:app --port 8001
cd frontend && BACKEND_PORT=8001 npm run dev
```

## Build

```bash
cd frontend
npm run build    # emits frontend/dist/
```

`vite build` (Rollup under the hood) compiles the `.vue` SFCs, bundles them
together with the Vue runtime, and writes content-hashed assets to
`frontend/dist/assets/`:

- `index-<hash>.js` — minified JS bundle: `main.js` + all components (templates
  compiled to render functions) + Vue runtime, tree-shaken.
- `index-<hash>.css` — all `<style scoped>` blocks, minified into one file.
- `index.html` — rewritten to reference the two hashed filenames.

The hash changes only when the contents change, so browsers can cache assets
long-term. `dist/` is regenerable build output and is gitignored — it is never
committed.

## Run the server

The backend serves `frontend/dist/` (build first, see above) plus the API.
One command (builds, then serves with 4 workers on `0.0.0.0`):

```bash
./scripts/prod.sh        # port 8000
./scripts/prod.sh 8001   # or any free port (WORKERS=2 ./scripts/prod.sh for workers)
```

Manual equivalent (from the repo root):

```bash
(cd frontend && npm run build)
uvicorn backend.main:app --host 0.0.0.0 --port 8000 --workers 4
```

- App: http://localhost:8000/ (static files from `dist/`, unknown routes fall
  back to `index.html` for SPA behavior; unknown `/api/*` routes 404)
- Health: http://localhost:8000/api/health
- Without `dist/`, `/` explains to run `npm run build`; `/api/health` still
  answers 200. Building after boot takes effect immediately, no restart needed.
