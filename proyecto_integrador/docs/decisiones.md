# Decisiones del proyecto

**Equipo:** Javier Alexander Aviles Darza y Leszi Astril Cabrera Tuz
**Dominio:** Tablero → Tarea

## Hito 1 · Contrato y mock

- **Construcción:** DTOs, reglas de validación, rutas REST, respuestas HTTP y esquema OpenAPI; suite de contrato en `tests/test_hito1.py`.
- **Decisión:** separar los esquemas de entrada/salida del almacenamiento para fijar el contrato antes de persistir.
- **Alternativa descartada:** empezar por la base de datos sin acordar respuestas y errores.
- **Trade-off:** el código acumulado ya usa SQLite; la entrega muestra el contrato con su suite, no mantiene un backend mock alternativo.
- **Siguiente:** registro, JWT, capas y autorización.

## Hito 2 · Capas y seguridad

- **Construcción:** routers, servicio, repositorio, modelos y esquemas separados; registro/login, Argon2, JWT y roles `user`/`admin`.
- **Decisión:** `Depends` inyecta sesión, repositorio y usuario. Se valida la propiedad del tablero padre antes de operar tareas.
- **Alternativa descartada:** contraseñas en texto plano o controles de acceso solo en cliente.
- **Trade-off:** JWT HS256 requiere una clave secreta larga fuera de Git y una expiración corta.
- **Siguiente:** migración reproducible y persistencia con controles OWASP.

## Hito 3 · Persistencia y OWASP

- **Construcción:** SQLAlchemy y migración Alembic inicial, SQLite local, commits transaccionales, búsqueda con ORM y CORS configurable por lista permitida. Crear/eliminar tarea actualiza el contador del tablero en la misma transacción.
- **Decisión:** los valores de búsqueda pasan por SQLAlchemy; ante fallo de escritura se revierte la sesión.
- **Alternativa descartada:** `create_all` como sustituto de migraciones y SQL concatenado.
- **Trade-off:** SQLite facilita ejecución local; PostgreSQL/despliegue se dejan para el Hito 4.
- **Siguiente:** SPA, Docker, pruebas E2E y demo.

### Verificación local

- Ejecutado el 3 de diciembre de 2026: `python -m pytest -q` — 30 pruebas aprobadas (8 de contrato, 10 de autenticación/autorización y 12 de persistencia/seguridad).
- Migración comprobada con `alembic upgrade head` y `alembic downgrade base` usando una base temporal; ambos comandos terminaron correctamente.
- Se observó una advertencia de compatibilidad de `TestClient` con la versión de Starlette instalada; no afecta el resultado de las pruebas.
- Las tres etiquetas existen. `v0.2-hito2` y `v0.3-hito3` apuntan al mismo commit acumulado; `v0.1-hito1` apunta a una línea histórica anterior.
- Se prepararon `docs/checkpoint-01.md`, `docs/checkpoint-02.md` y `docs/checkpoint-03.md` retrospectivamente el 3 de diciembre de 2026; las fechas oficiales, revisión, responsables y firmas siguen pendientes del equipo.
- Pendiente del equipo: validar con el docente la relación de esa historia y guardar evidencia de la demo.

## Hito 4 · SPA, Docker y demo

- **Construcción:** SPA en `frontend/` con HTML, CSS y JavaScript vanilla (sin frameworks ni build tools) servida por FastAPI en `GET /`; Dockerfile con `python:3.11-slim` fijo, dependencias antes que el código y usuario sin privilegios; `.dockerignore` para excluir `.env`, `.venv` y bases de datos; suite E2E en `tests/test_hito4.py`.
- **Decisión:** el token vive en `sessionStorage`, no en `localStorage`, para limitar su persistencia y borrarlo al cerrar la pestaña. Esto no protege contra XSS; por eso los datos ingresados por usuarios se insertan con `textContent` en vez de HTML. La SPA se sirve desde el mismo proceso de la API para evitar CORS en el flujo principal.
- **Alternativa descartada:** usar React/Vue con build tools (lo prohíbe la guía) y guardar el token en `localStorage` sin explicar el riesgo.
- **Trade-off:** sin framework hay más código manual para manejar el DOM, pero el entregable se explica y se ejecuta de punta a punta con `fetch`.

### Verificación local

- Ejecutado el 4 de diciembre de 2026: `python -m pytest -q` → **34 pruebas aprobadas** (8 del Hito 1, 10 del Hito 2, 13 del Hito 3 y 3 del Hito 4).
- Flujo integrado con FastAPI `TestClient`: los 7 pasos en verde → registro 201, login 200, crear principal 201, crear hijo 201, listar 200, eliminar 204, sin token 401 y recurso ajeno 403. No es una prueba de navegador ni contra un proceso Uvicorn real.
- `/`, `/health` y `/docs` responden 200 con la SPA servida en la raíz.
- `v1.0-final` existe y apunta al commit del Hito 4; faltan verificar `docker build` y guardar evidencia de la demo final.
- `alembic upgrade head` aplicado antes de arrancar: sin él la API responde `500 no such table` (error detectado y documentado en el README).

### Problema de despliegue resolví

La base SQLite nacía vacía y la API fallaba con `500 no such table: usuarios` porque las tablas las crea Alembic, no el arranque de la aplicación. Se resolvió ejecutando `alembic upgrade head` antes de `uvicorn` y dejando ese paso explícito en el README; además, `Dockerfile` y `.env.example` fijan `DATABASE_URL` para que el contenedor cree su propia base. Como un `docker run` sin pasos extra volvería al mismo error, el `CMD` del contenedor ahora aplica `alembic upgrade head` antes de arrancar Uvicorn.

### Qué aprendí al integrar el frontend

Aprendí a traducir un contrato HTTP en una interfaz: leer `error.mensaje` y `error.detalles` en las respuestas 401/403/422 y mostrarlos de forma comprensible, actualizar listas con `fetch` sin recargar la página, y manejar el estado de sesión (token y usuario) de forma que un 401 regrese al login en lugar de dejar la pantalla congelada.

### Qué haría con una semana más (sin implementarlo)

- Editar y eliminar tableros, y cambiar el estado de una tarea desde la lista.
- Página de registro/contraseña olvidada y roles visibles según `user`/`admin`.
- Despliegue en Render con PostgreSQL, pruebas E2E en el navegador (Playwright) y un Dockerfile con `docker-compose` para API y base separadas.

## Uso de IA

| Hitos | Consulta | Qué se usó | Qué debe verificar el equipo |
| --- | --- | --- | --- |
| 1–3 | Apoyo para estructurar implementación y documentación conforme a la guía | Borrador de API, capas, migración y textos | Instalar, ejecutar y revisar las pruebas y explicar las decisiones antes de entregar |
| 1–4 | Revisión técnica del proyecto y corrección de brechas verificables | Sobre uniforme de errores, inyección del servicio/repositorio, prueba real de rollback, protección de clave de producción y correcciones documentales | El equipo debe revisar, comprender y poder explicar cada cambio antes de defenderlo |
