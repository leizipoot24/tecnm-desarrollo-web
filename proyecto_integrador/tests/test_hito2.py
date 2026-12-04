def test_register_does_not_return_password_or_hash(client):
    response = client.post("/api/registro", json={"usuario": "ana", "password": "ClaveSegura123"})
    assert response.status_code == 201
    assert "password" not in response.json() and "hash" not in response.json()


def test_duplicate_registration_conflict(client):
    data = {"usuario": "ana", "password": "ClaveSegura123"}
    client.post("/api/registro", json=data)
    assert client.post("/api/registro", json=data).status_code == 409


def test_login_returns_bearer_token(client):
    client.post("/api/registro", json={"usuario": "ana", "password": "ClaveSegura123"})
    response = client.post("/api/token", json={"usuario": "ana", "password": "ClaveSegura123"})
    assert response.status_code == 200 and response.json()["token_type"] == "bearer"


def test_wrong_password_is_401(client):
    client.post("/api/registro", json={"usuario": "ana", "password": "ClaveSegura123"})
    assert client.post("/api/token", json={"usuario": "ana", "password": "OtraClave123"}).status_code == 401


def test_missing_token_is_401(client):
    assert client.get("/api/tableros").status_code == 401


def test_invalid_token_is_401(client):
    assert client.get("/api/tableros", headers={"Authorization": "Bearer invalid"}).status_code == 401


def test_authenticated_user_can_list(client, auth):
    assert client.get("/api/tableros", headers=auth).status_code == 200


def test_foreign_board_is_forbidden(client):
    def login(name):
        client.post("/api/registro", json={"usuario": name, "password": "ClaveSegura123"})
        return client.post("/api/token", json={"usuario": name, "password": "ClaveSegura123"}).json()["access_token"]
    owner = {"Authorization": f"Bearer {login('dueno')}"}
    stranger = {"Authorization": f"Bearer {login('visitante')}"}
    board = client.post("/api/tableros", headers=owner, json={"nombre": "Privado"}).json()
    assert client.get(f"/api/tableros/{board['id']}/tareas", headers=stranger).status_code == 403


def test_owner_can_delete_task(client, auth):
    board = client.post("/api/tableros", headers=auth, json={"nombre": "Curso"}).json()
    task = client.post(f"/api/tableros/{board['id']}/tareas", headers=auth, json={"titulo": "Leer"}).json()
    assert client.delete(f"/api/tareas/{task['id']}", headers=auth).status_code == 204


def test_openapi_lists_auth_routes(client):
    paths = client.get("/openapi.json").json()["paths"]
    assert "/api/registro" in paths and "/api/token" in paths
