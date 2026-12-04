from datetime import date
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class Credentials(BaseModel):
    usuario: str = Field(min_length=3, max_length=30, pattern=r"^[a-zA-Z0-9_.-]+$")
    password: str = Field(min_length=8, max_length=128)


class UserOut(BaseModel):
    id: int
    usuario: str
    rol: str
    model_config = ConfigDict(from_attributes=True)


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"


class ErrorDetail(BaseModel):
    campo: str
    mensaje: str


class ErrorBody(BaseModel):
    codigo: str
    mensaje: str
    detalles: list[ErrorDetail] | None = None


class ErrorEnvelope(BaseModel):
    error: ErrorBody


class BoardCreate(BaseModel):
    nombre: str = Field(min_length=1, max_length=80)
    descripcion: str = Field(default="", max_length=500)


class BoardOut(BoardCreate):
    id: int
    usuario_id: int
    tareas_count: int = 0
    model_config = ConfigDict(from_attributes=True)


class TaskCreate(BaseModel):
    titulo: str = Field(min_length=1, max_length=120)
    estado: Literal["pendiente", "en_progreso", "hecha"] = "pendiente"
    prioridad: Literal["baja", "media", "alta"] = "media"
    fecha_limite: date | None = None


class TaskOut(TaskCreate):
    id: int
    tablero_id: int
    model_config = ConfigDict(from_attributes=True)
