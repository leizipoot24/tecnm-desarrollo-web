from fastapi import APIRouter, Depends, HTTPException, Query, Response

from src.core.dependencies import commit_or_conflict, get_current_user, get_db, get_repository, get_service
from src.core.security import create_access_token, hash_password, verify_password
from src.models import Board, User
from src.repositories.data import DataRepository
from src.schemas.api import BoardCreate, BoardOut, Credentials, ErrorEnvelope, TaskCreate, TaskOut, TokenOut, UserOut
from src.services.data import DataService

_error_responses = {
    status: {"model": ErrorEnvelope, "description": "Error de la solicitud"}
    for status in (401, 403, 404, 405, 409, 422, 500)
}
router = APIRouter(prefix="/api", responses=_error_responses)


@router.post("/registro", response_model=UserOut, status_code=201)
def register(data: Credentials, db: Session = Depends(get_db), repo: DataRepository = Depends(get_repository)):
    if repo.user_by_name(data.usuario):
        raise HTTPException(status_code=409, detail="El usuario ya existe")
    user = repo.add_user(data.usuario, hash_password(data.password))
    commit_or_conflict(db)
    db.refresh(user)
    return user


@router.post("/token", response_model=TokenOut)
def login(data: Credentials, repo: DataRepository = Depends(get_repository)):
    user = repo.user_by_name(data.usuario)
    if user is None or not verify_password(data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Usuario o contraseña incorrectos", headers={"WWW-Authenticate": "Bearer"})
    return TokenOut(access_token=create_access_token(str(user.id), user.rol))


@router.get("/tableros", response_model=list[BoardOut])
def list_boards(user: User = Depends(get_current_user), repo: DataRepository = Depends(get_repository)):
    return repo.boards(None if user.rol == "admin" else user.id)


@router.post("/tableros", response_model=BoardOut, status_code=201)
def create_board(data: BoardCreate, user: User = Depends(get_current_user), service: DataService = Depends(get_service)):
    return service.create_board(data.nombre, data.descripcion, user.id)


def owned_board(board_id: int, user: User, repo: DataRepository) -> Board:
    board = repo.board(board_id)
    if board is None:
        raise HTTPException(status_code=404, detail="Tablero no encontrado")
    if board.usuario_id != user.id and user.rol != "admin":
        raise HTTPException(status_code=403, detail="No tienes permiso para acceder a este tablero")
    return board


@router.get("/tableros/{board_id}/tareas", response_model=list[TaskOut])
def list_tasks(board_id: int, estado: str | None = Query(default=None, pattern="^(pendiente|en_progreso|hecha)$"), user: User = Depends(get_current_user), repo: DataRepository = Depends(get_repository)):
    owned_board(board_id, user, repo)
    return repo.tasks(board_id, estado)


@router.post("/tableros/{board_id}/tareas", response_model=TaskOut, status_code=201)
def create_task(board_id: int, data: TaskCreate, user: User = Depends(get_current_user), repo: DataRepository = Depends(get_repository), service: DataService = Depends(get_service)):
    board = owned_board(board_id, user, repo)
    values = data.model_dump()
    if values["fecha_limite"] is not None:
        values["fecha_limite"] = values["fecha_limite"].isoformat()
    return service.create_task(board, values)


@router.get("/tareas/{task_id}", response_model=TaskOut)
def get_task(task_id: int, user: User = Depends(get_current_user), repo: DataRepository = Depends(get_repository)):
    task = repo.task(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    owned_board(task.tablero_id, user, repo)
    return task


@router.delete("/tareas/{task_id}", status_code=204)
def delete_task(task_id: int, user: User = Depends(get_current_user), repo: DataRepository = Depends(get_repository), service: DataService = Depends(get_service)):
    task = repo.task(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    board = owned_board(task.tablero_id, user, repo)
    service.delete_task(board, task)
    return Response(status_code=204)


@router.get("/tableros/buscar", response_model=list[BoardOut])
def search_boards(texto: str = Query(min_length=1, max_length=80), user: User = Depends(get_current_user), repo: DataRepository = Depends(get_repository)):
    return repo.search_boards(texto, None if user.rol == "admin" else user.id)
