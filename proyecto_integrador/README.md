# Organizador de tareas · Proyecto Integrador

**Curso:** Desarrollo de Aplicaciones Web (DAB-2201) · TecNM Campus Cancún
**Equipo:** Javier Alexander Aviles Darza y Leszi Astril Cabrera Tuz
**Dominio:** Tablero → Tarea
**Repositorio:** https://github.com/JavierAlexander2001/tecnm-desarrollo-web/tree/main/proyecto_integrador

API REST para que cada usuario organice sus tableros y tareas. Un administrador puede consultar los tableros de todos; cada usuario normal solo ve y modifica los propios.

## Alcance y reglas

- Tablero: nombre (1–80 caracteres), descripción (máximo 500) y propietario.
- Tarea: título (1–120), estado `pendiente`, `en_progreso` o `hecha`, prioridad `baja`, `media` o `alta`, y fecha límite opcional.
- Un tablero contiene muchas tareas. Solo el propietario o un administrador accede a ellas.
- Incluye SPA en `frontend/`, Dockerfile y flujo E2E (Hito 4).

## Stack

Python 3.10+, FastAPI, Pydantic, SQLAlchemy 2, Alembic, SQLite, JWT y Argon2. Las consultas se construyen con SQLAlchemy y parámetros; CORS usa una lista de orígenes permitidos.

## Instalación y ejecución

```powershell
cd proyecto_integrador
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Cambia `SECRET_KEY` en `.env` por una clave aleatoria larga. No subas `.env`.
En despliegues configura también `ENTORNO=production`; la aplicación rechaza al iniciar las claves de ejemplo o las claves menores de 32 caracteres.

```powershell
alembic upgrade head
uvicorn src.main:app --reload --port 8000
```

Documentación: <http://127.0.0.1:8000/docs>. Estado: <http://127.0.0.1:8000/health>. SPA: <http://127.0.0.1:8000/>.

> **Importante:** si la base está vacía, ejecuta `alembic upgrade head` antes de arrancar; si no, la API responde `500 no such table`.

## SPA (Hito 4)

En `frontend/` vive una página única en HTML, CSS y JavaScript vanilla (sin frameworks ni herramientas de build) que consume la API con `fetch`:

- Formulario de **login** y **registro**.
- Lista y creación de **tableros** (registros principales), con búsqueda por nombre.
- Lista y creación de **tareas** (hijos) del tablero seleccionado.
- **Eliminar** tarea con confirmación; la lista se actualiza sin recargar la página.
- Errores **401** (vuelve al login), **403**, **422**, **409** y de red visibles en un aviso.
- Errores de API con el mismo sobre `error.codigo` / `error.mensaje`; validaciones también incluyen `error.detalles`.
- El token se guarda en `sessionStorage` (se borra al cerrar la pestaña), no en `localStorage`. Esto limita su persistencia, pero no evita XSS.

## Docker

```powershell
docker build -t proyecto .
docker run --rm -p 8000:8000 --env-file .env proyecto
```

Luego abre <http://127.0.0.1:8000/>. Al arrancar el contenedor ejecuta `alembic upgrade head` y después Uvicorn, así que la base queda lista sin pasos extra. La imagen usa `python:3.11-slim` fijo, instala dependencias antes de copiar el código, corre como usuario `appuser` (no root) y **no incluye `.env`** (excluido en `.dockerignore`).

## Rutas

| Método | Ruta | Descripción | Auth |
| --- | --- | --- | --- |
| GET | `/health` | Estado | No |
| POST | `/api/registro` | Registra usuario | No |
| POST | `/api/token` | Login y JWT | No |
| GET | `/api/tableros` | Lista propios; admin lista todos | Sí |
| POST | `/api/tableros` | Crea tablero | Sí |
| GET | `/api/tableros/buscar?texto=clase` | Busca por nombre | Sí |
| GET | `/api/tableros/{id}/tareas?estado=pendiente` | Lista tareas | Sí |
| POST | `/api/tableros/{id}/tareas` | Crea tarea | Sí |
| GET | `/api/tareas/{id}` | Consulta tarea | Sí |
| DELETE | `/api/tareas/{id}` | Elimina tarea | Sí |

Registro de ejemplo: `POST /api/registro` con `{"usuario":"ana","password":"ClaveSegura123"}`. Usa el token devuelto por `/api/token` como `Authorization: Bearer <token>`.

Para poblar datos de demo de forma explícita, define `SEED_ADMIN_USER` y `SEED_ADMIN_PASSWORD` (mínimo 12 caracteres) en el entorno y ejecuta `python -m seed`. El script no tiene credenciales por defecto.

## Hitos

| Hito | Contenido | Tag |
| --- | --- | --- |
| 1 | Contrato, validación y pruebas de API | `v0.1-hito1` |
| 2 | Capas, registro/login, JWT y roles | `v0.2-hito2` |
| 3 | SQLite, migración, transacciones y controles OWASP | `v0.3-hito3` |
| 4 | SPA, Docker y demo | `v1.0-final` |

El código evoluciona hasta el **Hito 4**. Consulta [la guía](GUIA.md), [la propuesta](docs/00-propuesta.md), [las decisiones](docs/decisiones.md), los [checkpoints 1](docs/checkpoint-01.md), [2](docs/checkpoint-02.md) y [3](docs/checkpoint-03.md), y los requisitos en `docs/hito-*.md`.

## Flujo E2E (Hito 4)

| # | Paso | Resultado esperado |
| :---: | :--- | :--- |
| 1 | Registro | 201 y usuario creado |
| 2 | Login | 200 y token |
| 3 | Crear principal | 201 |
| 4 | Crear hijo y listar | 201 y 200 con el hijo |
| 5 | Eliminar hijo | 204 y lista sin el hijo |
| 6 | Acceso sin token | 401 |
| 7 | Acceso a recurso ajeno | 403 |

Estos 7 pasos están automatizados en `tests/test_hito4.py` y se ejecutan con `pytest -q`.

## Pruebas

```powershell
pytest -q
```

**34 pruebas:** 8 de contrato (Hito 1), 10 de autenticación/autorización (Hito 2), 13 de persistencia/seguridad (Hito 3) y 3 del Hito 4 (flujo E2E + SPA).

## Equipo y autoría

Ambos integrantes deben comprender, ejecutar y revisar el código. Las consultas asistidas por IA se registran en `docs/decisiones.md`.

## Estado de revisión

Actualizado el 4 de diciembre de 2026:

- **Código:** los hitos 1–4 están en `main`. `src/` contiene la aplicación completa y `frontend/` la SPA del Hito 4.
- **Pruebas:** verificadas el 04/12/2026 → `pytest -q` = **34 aprobadas** (8 de contrato, 10 de auth, 13 de persistencia y 3 del Hito 4). `/health`, `/docs` y `/` responden 200.
- **Flujo integrado:** los 7 pasos (registro → login → crear principal → crear hijo → listar → eliminar → 401/403) pasan con `TestClient`; aún falta una prueba en navegador contra un servidor levantado con Uvicorn.
- **Migración:** `alembic upgrade head` y `alembic downgrade base` terminaron con código 0.
- **Docker:** `Dockerfile` y `.dockerignore` listos; `docker build` **pendiente de probar** en una máquina con Docker instalado.
- **Etiquetas:** en GitHub existen `v0.1-hito1`, `v0.2-hito2`, `v0.3-hito3` y `v1.0-final`. `v0.2-hito2` y `v0.3-hito3` apuntan al mismo commit acumulado; `v0.1-hito1` está en una línea histórica distinta.
- **Pendientes:** `docker build`, demo de 5 minutos con evidencia; también faltan la firma de Javier y la evaluación de pares en `docs/equipo.md`.

Las páginas `docs/hito-*.md` y `docs/rubrica.md` son la guía de evaluación, no registros de aceptación docente.
