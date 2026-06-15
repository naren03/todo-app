from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

from app.config import settings
from app.database import create_tables
from app.api.routes import todos as todos_router

app = FastAPI(
    title=settings.app_name,
    description="A single-user todo list REST API built with FastAPI and SQLAlchemy.",
    version="1.0.0",
    debug=settings.debug,
)

# ---------------------------------------------------------------------------
# CORS — allows the frontend (opened as a file or served separately) to call
# ---------------------------------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------------------------------
# Routers
# ---------------------------------------------------------------------------
app.include_router(todos_router.router)

# ---------------------------------------------------------------------------
# Serve the frontend static files at /ui  (optional convenience)
# ---------------------------------------------------------------------------
_frontend_dir = os.path.join(
    os.path.dirname(__file__), "..", "..", "frontend"
)

if os.path.isdir(_frontend_dir):
    app.mount("/static", StaticFiles(directory=_frontend_dir), name="static")

    @app.get("/", include_in_schema=False)
    def serve_frontend():
        return FileResponse(os.path.join(_frontend_dir, "index.html"))


# ---------------------------------------------------------------------------
# Startup
# ---------------------------------------------------------------------------
@app.on_event("startup")
def on_startup():
    create_tables()
