"""Create an initial admin and five sample tasks from environment settings."""
import os

from sqlalchemy import select

from src.core.database import SessionLocal
from src.core.security import hash_password
from src.models import Board, Task, User


def seed():
    username = os.environ.get("SEED_ADMIN_USER")
    password = os.environ.get("SEED_ADMIN_PASSWORD")
    if not username or not password or len(password) < 12:
        raise SystemExit("Define SEED_ADMIN_USER y SEED_ADMIN_PASSWORD (mínimo 12 caracteres) en el entorno.")
    with SessionLocal.begin() as db:
        admin = db.scalar(select(User).where(User.usuario == username))
        if admin is None:
            admin = User(usuario=username, password_hash=hash_password(password), rol="admin")
            db.add(admin)
            db.flush()
        if not admin.boards:
            board = Board(nombre="Tablero de ejemplo", descripcion="Datos iniciales para la demo", owner=admin)
            board.tasks = [Task(titulo=f"Tarea de ejemplo {i}", estado="pendiente", prioridad="media") for i in range(1, 6)]
            board.tareas_count = len(board.tasks)
            db.add(board)


if __name__ == "__main__":
    seed()
