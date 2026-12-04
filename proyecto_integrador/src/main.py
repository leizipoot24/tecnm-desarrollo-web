from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from src.core.config import settings
from src.routers.api import router

FRONTEND = Path(__file__).resolve().parent.parent / "frontend"

app = FastAPI(title="API de tableros y tareas", version="1.0.0", description="API académica para organizar tableros y tareas.")
app.add_middleware(CORSMiddleware, allow_origins=settings.allowed_origins, allow_credentials=True, allow_methods=["GET", "POST", "DELETE", "OPTIONS"], allow_headers=["Authorization", "Content-Type"])
app.include_router(router)

# Archivos de la SPA (HTML, CSS y JS vanilla)
app.mount("/frontend", StaticFiles(directory=FRONTEND), name="frontend")


@app.get("/", include_in_schema=False)
def spa():
    """Sirve la SPA en la raíz."""
    return FileResponse(FRONTEND / "index.html")


@app.get("/health", tags=["salud"])
def health():
    return {"status": "ok"}
