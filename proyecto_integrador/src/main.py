from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.core.config import settings
from src.routers.api import router

app = FastAPI(title="API de tableros y tareas", version="0.3.0", description="API académica para organizar tableros y tareas.")
app.add_middleware(CORSMiddleware, allow_origins=settings.allowed_origins, allow_credentials=True, allow_methods=["GET", "POST", "DELETE", "OPTIONS"], allow_headers=["Authorization", "Content-Type"])
app.include_router(router)


@app.get("/health", tags=["salud"])
def health():
    return {"status": "ok"}
