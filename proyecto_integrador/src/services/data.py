from sqlalchemy.orm import Session

from src.models import Board, Task
from src.repositories.data import DataRepository


class DataService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = DataRepository(db)

    def create_board(self, name: str, description: str, user_id: int):
        board = Board(nombre=name, descripcion=description, usuario_id=user_id)
        self.db.add(board)
        self.db.commit()
        self.db.refresh(board)
        return board

    def create_task(self, board: Board, data: dict):
        task = Task(tablero_id=board.id, **data)
        try:
            self.db.add(task)
            board.tareas_count += 1
            self.db.flush()
            # El alta y el incremento del contador se confirman como una sola unidad.
            self.db.commit()
        except Exception:
            self.db.rollback()
            raise
        self.db.refresh(task)
        return task
