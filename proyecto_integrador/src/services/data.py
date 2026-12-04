from sqlalchemy.orm import Session

from src.models import Board, Task
from src.repositories.data import DataRepository


class DataService:
    def __init__(self, db: Session, repo: DataRepository | None = None):
        self.db = db
        self.repo = repo or DataRepository(db)

    def _write(self, operation):
        try:
            entity = operation()
            self.db.commit()
        except Exception:
            self.db.rollback()
            raise
        self.db.refresh(entity)
        return entity

    def create_board(self, name: str, description: str, user_id: int):
        return self._write(lambda: self.repo.add_board(name, description, user_id))

    def create_task(self, board: Board, data: dict):
        # El alta y el incremento del contador se confirman como una sola unidad.
        return self._write(lambda: self.repo.add_task(board, data))

    def delete_task(self, board: Board, task: Task):
        def delete():
            self.repo.delete_task(board, task)
            return board

        return self._write(delete)
