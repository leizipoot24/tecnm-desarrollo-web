from pathlib import Path
import logging

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from starlette.exceptions import HTTPException as StarletteHTTPException

from src.core.config import settings
from src.routers.api import router

FRONTEND = Path(__file__).resolve().parent.parent / "frontend"

app = FastAPI(title="API de tableros y tareas", version="1.0.0", description="API académica para organizar tableros y tareas.")
logger = logging.getLogger(__name__)
app.add_middleware(CORSMiddleware, allow_origins=settings.allowed_origins, allow_credentials=True, allow_methods=["GET", "POST", "DELETE", "OPTIONS"], allow_headers=["Authorization", "Content-Type"])
app.include_router(router)


@app.exception_handler(StarletteHTTPException)
async def http_error_handler(_request, exc: StarletteHTTPException):
    codes = {401: "no_autorizado", 403: "prohibido", 404: "no_encontrado", 405: "metodo_no_permitido", 409: "conflicto"}
    message = exc.detail if isinstance(exc.detail, str) else "La solicitud no pudo completarse."
    return JSONResponse(
        status_code=exc.status_code,
        headers=exc.headers,
        content={"error": {"codigo": codes.get(exc.status_code, "error_http"), "mensaje": message}},
    )


@app.exception_handler(RequestValidationError)
async def validation_error_handler(_request, exc: RequestValidationError):
    details = [
        {"campo": ".".join(str(part) for part in error["loc"] if part != "body"), "mensaje": error["msg"]}
        for error in exc.errors()
    ]
    return JSONResponse(
        status_code=422,
        content={"error": {"codigo": "validacion_error", "mensaje": "La solicitud contiene datos inválidos.", "detalles": details}},
    )


@app.exception_handler(Exception)
async def unexpected_error_handler(_request, exc: Exception):
    logger.error("Error no controlado en la API", exc_info=(type(exc), exc, exc.__traceback__))
    return JSONResponse(
        status_code=500,
        content={"error": {"codigo": "error_interno", "mensaje": "Ocurrió un error interno."}},
    )

# Archivos de la SPA (HTML, CSS y JS vanilla)
app.mount("/frontend", StaticFiles(directory=FRONTEND), name="frontend")


@app.get("/", include_in_schema=False)
def spa():
    """Sirve la SPA en la raíz."""
    return FileResponse(FRONTEND / "index.html")


@app.get("/health", tags=["salud"])
def health():
    return {"status": "ok"}
