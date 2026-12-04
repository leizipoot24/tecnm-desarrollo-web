def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_create_board(client, auth):
    assert client.post("/api/tableros", headers=auth, json={"nombre": "Curso"}).status_code == 201


def test_reject_invalid_board(client, auth):
    assert client.post("/api/tableros", headers=auth, json={"nombre": ""}).status_code == 422


def test_list_boards(client, auth):
    client.post("/api/tableros", headers=auth, json={"nombre": "Curso"})
    assert len(client.get("/api/tableros", headers=auth).json()) == 1


def test_create_task(client, auth):
    board = client.post("/api/tableros", headers=auth, json={"nombre": "Curso"}).json()
    assert client.post(f"/api/tableros/{board['id']}/tareas", headers=auth, json={"titulo": "Leer"}).status_code == 201


def test_missing_board_returns_404(client, auth):
    assert client.post("/api/tableros/999/tareas", headers=auth, json={"titulo": "Leer"}).status_code == 404


def test_delete_then_missing_task(client, auth):
    board = client.post("/api/tableros", headers=auth, json={"nombre": "Curso"}).json()
    task = client.post(f"/api/tableros/{board['id']}/tareas", headers=auth, json={"titulo": "Leer"}).json()
    assert client.delete(f"/api/tareas/{task['id']}", headers=auth).status_code == 204
    assert client.get(f"/api/tareas/{task['id']}", headers=auth).status_code == 404


def test_unsupported_method(client, auth):
    assert client.patch("/api/tableros", headers=auth).status_code == 405
