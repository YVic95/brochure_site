"""FastAPI stub serving the built frontend + health check."""

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

app = FastAPI(title="brochure-site")

BACKEND_DIR = Path(__file__).resolve().parent
DIST_DIR = BACKEND_DIR.parent / "frontend" / "dist"


@app.get("/api/health")
def health():
    return {"status": "ok"}


if DIST_DIR.is_dir():

    @app.get("/{full_path:path}")
    def frontend(full_path: str):
        candidate = DIST_DIR / full_path
        if full_path and candidate.is_file():
            return FileResponse(candidate)
        return FileResponse(DIST_DIR / "index.html")

else:

    @app.get("/")
    def index_missing_build():
        return {
            "detail": "frontend/dist not found. Run `npm run build` in frontend/."
        }
