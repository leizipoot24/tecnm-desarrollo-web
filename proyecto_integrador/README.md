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
- No incluye SPA, despliegue ni Docker: corresponden al Hito 4.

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

```powershell
alembic upgrade head
uvicorn src.main:app --reload --port 8000
```

Documentación: <http://127.0.0.1:8000/docs>. Estado: <http://127.0.0.1:8000/health>.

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

El código evoluciona hasta el Hito 3. Consulta [la guía](GUIA.md), [la propuesta](docs/00-propuesta.md), [las decisiones](docs/decisiones.md), los [checkpoints 1](docs/checkpoint-01.md), [2](docs/checkpoint-02.md) y [3](docs/checkpoint-03.md), y los requisitos en `docs/hito-*.md`.

## Pruebas

```powershell
pytest -q
```

Las suites por hito incluyen 8 casos de contrato, 10 de autenticación/autorización y 12 de persistencia/seguridad.

## Equipo y autoría

Ambos integrantes deben comprender, ejecutar y revisar el código. Las consultas asistidas por IA se registran en `docs/decisiones.md`.

## Estado de revisión

Actualizado el 3 de diciembre de 2026:

- **Código:** los hitos 1–3 están en `main` desde las 14:42 de ese día (commit `d0397d6`). `src/` contiene la aplicación completa (`main.py`, `routers/`, `services/`, `repositories/`, `models/`, `schemas/`, `core/`).
- **Pruebas:** verificadas en un clon limpio el 03/12/2026 → `pytest -q` = **30 aprobadas** (8 del Hito 1, 10 del Hito 2, 12 del Hito 3). El snapshot del tag `v0.1-hito1` también se ejecutó por separado: **8 aprobadas**. `/health`, `/docs` y `/openapi.json` responden 200 (7 rutas documentadas).
- **Migración:** `alembic upgrade head` y `alembic downgrade base` terminaron con código 0 el 03/12/2026.
- **Etiquetas:** existen `v0.1-hito1`, `v0.2-hito2` y `v0.3-hito3`; `v0.2` y `v0.3` apuntan al mismo commit acumulado (`29d6831`) y `v0.1` está en una línea histórica anterior — pendiente de confirmación del docente.
- **Checkpoints:** `docs/checkpoint-01.md`, `checkpoint-02.md` y `checkpoint-03.md` completados el 03/12/2026 con evidencia reproducible; faltan fecha oficial, revisión y firmas del equipo.
- **Pendientes:** datos de contacto y reparto en `docs/equipo.md`, firmas de los checkpoints y evidencia de demo del Hito 4 (SPA, Docker y E2E aún no construidos).

Las páginas `docs/hito-*.md` y `docs/rubrica.md` son la guía de evaluación, no registros de aceptación docente.
