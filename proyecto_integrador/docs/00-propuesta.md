# Propuesta · Organizador de tareas

**Curso:** Desarrollo de Aplicaciones Web (DAB-2201) · TecNM Campus Cancún
**Equipo:** Javier Alexander Aviles Darza y Leszi Astril Cabrera Tuz
**Dominio:** Tablero → Tarea

## Problema y usuario

Estudiantes y equipos pequeños suelen repartir pendientes entre mensajes y notas sueltas. Este sistema reúne tareas en tableros, permite consultar su estado y deja que cada integrante administre sus propios registros.

## Entidades y reglas

- **Tablero:** `id`, `nombre` (1–80), `descripcion` (0–500), `usuario_id`.
- **Tarea:** `id`, `tablero_id`, `titulo` (1–120), `estado` (`pendiente`, `en_progreso`, `hecha`), `prioridad` (`baja`, `media`, `alta`), `fecha_limite` opcional.
- **Usuario:** `id`, `usuario` único (3–30), `password_hash`, `rol` (`user` o `admin`). Nunca se devuelve la contraseña.
- Relación: un tablero tiene muchas tareas; cada operación protegida comprueba el dueño.

## Contrato

| Método | Ruta | Hito |
| --- | --- | --- |
| GET | `/health` | 1 |
| GET / POST | `/api/tableros` | 1 |
| GET / POST | `/api/tableros/{id}/tareas` | 1 |
| GET / DELETE | `/api/tareas/{id}` | 1 |
| POST | `/api/registro` | 2 |
| POST | `/api/token` | 2 |
| GET | `/api/tableros/buscar?texto=...` | 3 |

Las rutas de negocio usan usuario fijo en Hito 1 y Bearer JWT en Hitos 2 y 3. Errores esperados: 401 sin token válido, 403 por recurso ajeno, 404 si no existe y 422 si falla la validación.

## Arquitectura y plan

FastAPI/Pydantic, SQLAlchemy 2, Alembic, SQLite, JWT y Argon2; frontend vanilla queda para Hito 4. Hito 1 define el contrato y pruebas; Hito 2 separa routers, servicios y repositorios e incorpora roles; Hito 3 usa migraciones, persistencia, transacciones, búsqueda parametrizada y CORS por lista blanca.

## Riesgos

| Riesgo | Mitigación |
| --- | --- |
| Exposición de datos ajenos | Verificar propiedad en cada operación y cubrir user/admin |
| Inyección SQL | Consultas SQLAlchemy parametrizadas |
| Pérdida de datos | Probar upgrade/downgrade con base temporal |

**Pendiente del equipo:** completar fecha, confirmar reparto de roles y firmar el acuerdo. El README histórico del Hito 1 ya registra el dominio Tablero → Tarea.

## Estado de implementación (revisión local)

La rama `main` contiene la implementación acumulada hasta persistencia y seguridad del Hito 3. El 3 de diciembre de 2026 se ejecutaron las 30 pruebas automatizadas y la migración se aplicó y revirtió en una base temporal. La versión etiquetada del Hito 1 conserva la API en memoria; `main` usa SQLite y JWT. El equipo debe confirmar con el docente si esta línea histórica separada satisface la forma de entrega solicitada.
