def test_board_created_in_database(client, auth):
    board = client.post("/api/tableros", headers=auth, json={"nombre": "Persistente"}).json()
    assert client.get("/api/tableros", headers=auth).json()[0]["id"] == board["id"]


def test_task_relation_and_state_filter(client, auth):
    board = client.post("/api/tableros", headers=auth, json={"nombre": "Curso"}).json()
    client.post(f"/api/tableros/{board['id']}/tareas", headers=auth, json={"titulo": "Hecha", "estado": "hecha"})
    client.post(f"/api/tableros/{board['id']}/tareas", headers=auth, json={"titulo": "Pendiente"})
    rows = client.get(f"/api/tableros/{board['id']}/tareas?estado=pendiente", headers=auth).json()
    assert len(rows) == 1 and rows[0]["titulo"] == "Pendiente"


def test_invalid_task_enum_is_422(client, auth):
    board = client.post("/api/tableros", headers=auth, json={"nombre": "Curso"}).json()
    assert client.post(f"/api/tableros/{board['id']}/tareas", headers=auth, json={"titulo": "X", "estado": "otro"}).status_code == 422


def test_composite_task_create_rolls_back_if_constraint_fails(client, auth, db_session):
    import pytest
    from sqlalchemy import func, select
    from sqlalchemy.exc import IntegrityError

    from src.models import Board, Task
    from src.services.data import DataService

    board_data = client.post("/api/tableros", headers=auth, json={"nombre": "Curso"}).json()
    board = db_session.get(Board, board_data["id"])
    with pytest.raises(IntegrityError):
        DataService(db_session).create_task(
            board,
            {"titulo": "Inválida", "estado": "estado_invalido", "prioridad": "media", "fecha_limite": None},
        )

    db_session.expire_all()
    assert db_session.scalar(select(func.count()).select_from(Task)) == 0
    assert db_session.get(Board, board_data["id"]).tareas_count == 0


def test_task_and_board_counter_change_together(client, auth):
    board = client.post("/api/tableros", headers=auth, json={"nombre": "Curso"}).json()
    client.post(f"/api/tableros/{board['id']}/tareas", headers=auth, json={"titulo": "X"})
    assert client.get("/api/tableros", headers=auth).json()[0]["tareas_count"] == 1
    task = client.get(f"/api/tableros/{board['id']}/tareas", headers=auth).json()[0]
    client.delete(f"/api/tareas/{task['id']}", headers=auth)
    assert client.get("/api/tableros", headers=auth).json()[0]["tareas_count"] == 0


def test_search_normal_text(client, auth):
    client.post("/api/tableros", headers=auth, json={"nombre": "Proyecto web"})
    assert len(client.get("/api/tableros/buscar?texto=web", headers=auth).json()) == 1


def test_search_sql_injection_string_is_parameterized(client, auth):
    client.post("/api/tableros", headers=auth, json={"nombre": "Privado"})
    rows = client.get("/api/tableros/buscar?texto=%27%20OR%20%271%27%3D%271", headers=auth).json()
    assert rows == []


def test_search_is_scoped_to_owner(client):
    def make_user(name):
        client.post("/api/registro", json={"usuario": name, "password": "ClaveSegura123"})
        token = client.post("/api/token", json={"usuario": name, "password": "ClaveSegura123"}).json()["access_token"]
        return {"Authorization": f"Bearer {token}"}
    first, second = make_user("primero"), make_user("segundo")
    client.post("/api/tableros", headers=first, json={"nombre": "Secreto"})
    assert client.get("/api/tableros/buscar?texto=Secreto", headers=second).json() == []


def test_cors_allows_configured_local_origin(client):
    response = client.options("/api/tableros", headers={"Origin": "http://localhost:8000", "Access-Control-Request-Method": "GET"})
    assert response.headers.get("access-control-allow-origin") == "http://localhost:8000"


def test_cors_does_not_allow_other_origin(client):
    response = client.options("/api/tableros", headers={"Origin": "https://evil.example", "Access-Control-Request-Method": "GET"})
    assert "access-control-allow-origin" not in response.headers


def test_user_cannot_delete_foreign_task(client):
    def make_user(name):
        client.post("/api/registro", json={"usuario": name, "password": "ClaveSegura123"})
        value = client.post("/api/token", json={"usuario": name, "password": "ClaveSegura123"}).json()["access_token"]
        return {"Authorization": f"Bearer {value}"}
    owner, other = make_user("autor"), make_user("otro")
    board = client.post("/api/tableros", headers=owner, json={"nombre": "Privado"}).json()
    task = client.post(f"/api/tableros/{board['id']}/tareas", headers=owner, json={"titulo": "X"}).json()
    assert client.delete(f"/api/tareas/{task['id']}", headers=other).status_code == 403


def test_cors_preflight_contains_methods(client):
    response = client.options("/api/tableros", headers={"Origin": "http://localhost:8000", "Access-Control-Request-Method": "POST"})
    assert "POST" in response.headers.get("access-control-allow-methods", "")


def test_production_settings_reject_the_default_secret():
    import pytest
    from pydantic import ValidationError

    from src.core.config import Settings

    with pytest.raises(ValidationError):
        Settings(_env_file=None, entorno="production")
    with pytest.raises(ValidationError):
        Settings(_env_file=None, entorno="production", secret_key="replace-this-with-a-long-random-secret")


