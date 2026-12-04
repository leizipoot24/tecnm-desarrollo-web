from sqlalchemy import select
from sqlalchemy.orm import Session

from src.models import Board, Task, User


class DataRepository:
    def __init__(self, db: Session):
        self.db = db

    def user_by_name(self, name: str):
        return self.db.scalar(select(User).where(User.usuario == name))

    def add_user(self, name: str, password_hash: str):
        user = User(usuario=name, password_hash=password_hash)
        self.db.add(user)
        self.db.flush()
        return user

    def add_board(self, name: str, description: str, user_id: int):
        board = Board(nombre=name, descripcion=description, usuario_id=user_id)
        self.db.add(board)
        self.db.flush()
        return board

    def add_task(self, board: Board, data: dict):
        task = Task(tablero_id=board.id, **data)
        board.tareas_count += 1
        self.db.add(task)
        self.db.flush()
        return task

    def delete_task(self, board: Board, task: Task):
        board.tareas_count = max(0, board.tareas_count - 1)
        self.db.delete(task)

    def boards(self, user_id: int | None):
        query = select(Board).order_by(Board.id)
        if user_id is not None:
            query = query.where(Board.usuario_id == user_id)
        return list(self.db.scalars(query))

    def board(self, board_id: int):
        return self.db.get(Board, board_id)

    def tasks(self, board_id: int, state: str | None):
        query = select(Task).where(Task.tablero_id == board_id).order_by(Task.id)
        if state:
            query = query.where(Task.estado == state)
        return list(self.db.scalars(query))

    def task(self, task_id: int):
        return self.db.get(Task, task_id)

    def search_boards(self, text: str, user_id: int | None):
        query = select(Board).where(Board.nombre.ilike(f"%{text}%")).order_by(Board.id)
        if user_id is not None:
            query = query.where(Board.usuario_id == user_id)
        return list(self.db.scalars(query))
