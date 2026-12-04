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
    response = client.get("/api/tableros")
    assert response.status_code == 401
    assert response.json()["error"]["codigo"] == "no_autorizado"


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
    response = client.get(f"/api/tableros/{board['id']}/tareas", headers=stranger)
    assert response.status_code == 403
    assert response.json()["error"]["codigo"] == "prohibido"


def test_owner_can_delete_task(client, auth):
    board = client.post("/api/tableros", headers=auth, json={"nombre": "Curso"}).json()
    task = client.post(f"/api/tableros/{board['id']}/tareas", headers=auth, json={"titulo": "Leer"}).json()
    assert client.delete(f"/api/tareas/{task['id']}", headers=auth).status_code == 204


def test_admin_can_list_all_users_boards(client, auth, db_session):
    from src.models import User

    own = client.post("/api/tableros", headers=auth, json={"nombre": "Propio"})
    assert own.status_code == 201
    client.post("/api/registro", json={"usuario": "otro", "password": "ClaveSegura123"})
    other_token = client.post("/api/token", json={"usuario": "otro", "password": "ClaveSegura123"}).json()["access_token"]
    other_auth = {"Authorization": f"Bearer {other_token}"}
    other = client.post("/api/tableros", headers=other_auth, json={"nombre": "Ajeno"})
    assert other.status_code == 201

    admin = db_session.query(User).filter_by(usuario="ana").one()
    admin.rol = "admin"
    db_session.commit()

    response = client.get("/api/tableros", headers=auth)
    assert response.status_code == 200
    assert {board["nombre"] for board in response.json()} == {"Propio", "Ajeno"}
