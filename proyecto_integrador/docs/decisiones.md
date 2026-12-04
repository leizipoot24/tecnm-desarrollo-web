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

## Uso de IA

| Hitos | Consulta | Qué se usó | Qué debe verificar el equipo |
| --- | --- | --- | --- |
| 1–3 | Apoyo para estructurar implementación y documentación conforme a la guía | Borrador de API, capas, migración y textos | Instalar, ejecutar y revisar las pruebas y explicar las decisiones antes de entregar |
