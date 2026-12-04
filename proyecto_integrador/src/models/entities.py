from sqlalchemy import CheckConstraint, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.database import Base


class User(Base):
    __tablename__ = "usuarios"
    id: Mapped[int] = mapped_column(primary_key=True)
    usuario: Mapped[str] = mapped_column(String(30), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    rol: Mapped[str] = mapped_column(String(10), default="user")
    boards: Mapped[list["Board"]] = relationship(back_populates="owner", cascade="all, delete-orphan")


class Board(Base):
    __tablename__ = "tableros"
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(80))
    descripcion: Mapped[str] = mapped_column(Text, default="")
    tareas_count: Mapped[int] = mapped_column(Integer, default=0)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id", ondelete="CASCADE"), index=True)
    owner: Mapped[User] = relationship(back_populates="boards")
    tasks: Mapped[list["Task"]] = relationship(back_populates="board", cascade="all, delete-orphan")


class Task(Base):
    __tablename__ = "tareas"
    __table_args__ = (
        CheckConstraint("estado IN ('pendiente','en_progreso','hecha')", name="ck_tarea_estado"),
        CheckConstraint("prioridad IN ('baja','media','alta')", name="ck_tarea_prioridad"),
    )
    id: Mapped[int] = mapped_column(primary_key=True)
    tablero_id: Mapped[int] = mapped_column(ForeignKey("tableros.id", ondelete="CASCADE"), index=True)
    titulo: Mapped[str] = mapped_column(String(120))
    estado: Mapped[str] = mapped_column(String(20), default="pendiente")
    prioridad: Mapped[str] = mapped_column(String(10), default="media")
    fecha_limite: Mapped[str | None] = mapped_column(String(10), nullable=True)
    board: Mapped[Board] = relationship(back_populates="tasks")
