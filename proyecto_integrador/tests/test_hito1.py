def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_create_board(client, auth):
    assert client.post("/api/tableros", headers=auth, json={"nombre": "Curso"}).status_code == 201


def test_reject_invalid_board(client, auth):
    response = client.post("/api/tableros", headers=auth, json={"nombre": ""})
    assert response.status_code == 422
    assert response.json()["error"]["codigo"] == "validacion_error"
    assert response.json()["error"]["detalles"]


def test_list_boards(client, auth):
    client.post("/api/tableros", headers=auth, json={"nombre": "Curso"})
    assert len(client.get("/api/tableros", headers=auth).json()) == 1


def test_create_task(client, auth):
    board = client.post("/api/tableros", headers=auth, json={"nombre": "Curso"}).json()
    assert client.post(f"/api/tableros/{board['id']}/tareas", headers=auth, json={"titulo": "Leer"}).status_code == 201


def test_missing_board_returns_404(client, auth):
    response = client.post("/api/tableros/999/tareas", headers=auth, json={"titulo": "Leer"})
    assert response.status_code == 404
    assert response.json()["error"]["codigo"] == "no_encontrado"


def test_delete_then_missing_task(client, auth):
    board = client.post("/api/tableros", headers=auth, json={"nombre": "Curso"}).json()
    task = client.post(f"/api/tableros/{board['id']}/tareas", headers=auth, json={"titulo": "Leer"}).json()
    assert client.delete(f"/api/tareas/{task['id']}", headers=auth).status_code == 204
    assert client.get(f"/api/tareas/{task['id']}", headers=auth).status_code == 404


def test_openapi_and_unsupported_method(client, auth):
    schema = client.get("/openapi.json").json()
    paths = schema["paths"]
    assert "/api/registro" in paths and "/api/token" in paths
    response_schema = paths["/api/tableros"]["post"]["responses"]["422"]["content"]["application/json"]["schema"]
    assert response_schema["$ref"].endswith("/ErrorEnvelope")
    response = client.patch("/api/tableros", headers=auth)
    assert response.status_code == 405
    assert response.json()["error"]["codigo"] == "metodo_no_permitido"
