"""Hito 4 · Flujo E2E mínimo sobre la SPA + API.

Recorre los 7 pasos de docs/hito-4.md:
registro -> login -> crear principal -> crear hijo -> listar -> eliminar -> 401/403
"""


def test_flujo_e2e_completo(client):
    # 1. Registro -> 201
    r = client.post("/api/registro", json={"usuario": "e2e_user", "password": "ClaveSegura123"})
    assert r.status_code == 201

    # 2. Login -> 200 y token
    r = client.post("/api/token", json={"usuario": "e2e_user", "password": "ClaveSegura123"})
    assert r.status_code == 200
    token = r.json()["access_token"]
    auth = {"Authorization": f"Bearer {token}"}

    # 3. Crear principal -> 201
    r = client.post("/api/tableros", json={"nombre": "Tablero E2E", "descripcion": "flujo final"}, headers=auth)
    assert r.status_code == 201
    tablero_id = r.json()["id"]

    # 4. Crear hijo -> 201 y listar -> 200 con el hijo
    r = client.post(
        f"/api/tableros/{tablero_id}/tareas",
        json={"titulo": "Tarea E2E", "estado": "pendiente", "prioridad": "alta"},
        headers=auth,
    )
    assert r.status_code == 201
    tarea_id = r.json()["id"]

    r = client.get(f"/api/tableros/{tablero_id}/tareas", headers=auth)
    assert r.status_code == 200
    assert any(t["id"] == tarea_id for t in r.json())

    # 5. Eliminar hijo -> 204 y la lista queda sin el hijo
    r = client.delete(f"/api/tareas/{tarea_id}", headers=auth)
    assert r.status_code == 204
    r = client.get(f"/api/tableros/{tablero_id}/tareas", headers=auth)
    assert all(t["id"] != tarea_id for t in r.json())

    # 6. Acceso sin token -> 401
    r = client.get("/api/tableros")
    assert r.status_code == 401

    # 7. Acceso a recurso ajeno -> 403
    client.post("/api/registro", json={"usuario": "otro_user", "password": "ClaveSegura123"})
    otro_token = client.post("/api/token", json={"usuario": "otro_user", "password": "ClaveSegura123"}).json()[
        "access_token"
    ]
    r = client.get(f"/api/tableros/{tablero_id}/tareas", headers={"Authorization": f"Bearer {otro_token}"})
    assert r.status_code == 403


def test_spa_se_sirve_en_la_raiz(client):
    """GET / devuelve el HTML de la SPA y /health responde ok."""
    r = client.get("/")
    assert r.status_code == 200
    assert "text/html" in r.headers["content-type"]
    assert "Organizador de tareas" in r.text

    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_archivos_estaticos_de_la_spa(client):
    """CSS y JS de la SPA responden correctamente."""
    r = client.get("/frontend/styles.css")
    assert r.status_code == 200
    r = client.get("/frontend/app.js")
    assert r.status_code == 200
    assert "sessionStorage" in r.text
