"""FastAPI stub serving the built frontend + health check."""

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse, JSONResponse

app = FastAPI(title="brochure-site")

BACKEND_DIR = Path(__file__).resolve().parent
DIST_DIR = BACKEND_DIR.parent / "frontend" / "dist"
DIST_ROOT = DIST_DIR.resolve()


def _not_found():
    return JSONResponse({"detail": "Not Found"}, status_code=404)


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.get("/{full_path:path}")
def serve_frontend(full_path: str):
    # Never swallow API routes: unknown /api/* is a 404, not index.html.
    if full_path == "api" or full_path.startswith("api/"):
        return _not_found()
    # Decided at request time so `npm run build` after boot just works.
    if DIST_DIR.is_dir():
        target = (DIST_DIR / full_path).resolve()
        if not target.is_relative_to(DIST_ROOT):
            return _not_found()
        if full_path and target.is_file():
            return FileResponse(target)
        index = DIST_DIR / "index.html"
        if index.is_file():
            return FileResponse(index)
    return JSONResponse(
        {"detail": "frontend/dist not found. Run `npm run build` in frontend/."},
        status_code=404,
    )
