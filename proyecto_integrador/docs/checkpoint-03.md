# Checkpoint 03 · Estado del Hito 3 y ensayo del Hito 4

**Equipo:** Javier Alexander Aviles Darza y Leizi Astril Poot Cabrera 
**Dominio:** Tablero → Tarea  
**Sesión objetivo:** 35 · **Preparado:** 03/12/2026 (entrega retroactiva)  
**Repositorio:** https://github.com/JavierAlexander2001/tecnm-desarrollo-web  
**Tag / commit:** `v0.3-hito3` · `29d6831` (commit acumulado; ver bloqueo)  
**Pruebas:** 12/12 del Hito 3 (dentro de 30/30 en `main`)  
**OpenAPI:** `http://127.0.0.1:8000/docs`

> Este checkpoint conserva el estado del equipo al cierre de la sesión 35. El Hito 4 se agregó después; su estado actualizado se anota en la sección 2.

## 1. Hecho (con evidencia)

- [x] Modelos ORM (SQLAlchemy 2) y migración Alembic en `src/` y `migrations/`; script `seed.py` para datos de ejemplo.
- [x] Persistencia SQLite con transacciones: crear o eliminar una tarea actualiza el contador del tablero en la misma transacción; ante fallo de escritura se revierte la sesión.
- [x] Búsqueda parametrizada por nombre (`GET /api/tableros/buscar?texto=...`) construida con SQLAlchemy; CORS con lista blanca configurable por variable de entorno.
- [x] Doce pruebas de persistencia/seguridad en verde (03/12/2026, clon limpio): **12/12**.
- [x] Migración verificada el 03/12/2026: `alembic upgrade head` y `alembic downgrade base` terminaron con código 0 sobre una base de prueba.
- [x] `docs/decisiones.md` con la página del Hito 3 (esquema elegido, operación transaccional y por qué, protección de la búsqueda).
- [x] Etiqueta [`v0.3-hito3`](https://github.com/JavierAlexander2001/tecnm-desarrollo-web/tree/v0.3-hito3/proyecto_integrador) empujada a GitHub.
- [x] Capturas de los hitos 1–3 en `docs/evidencias/`.

**Estado del Hito 4 al cierre de sesión 35:** aún no había interfaz, Docker ni E2E. El código del Hito 4 se agregó posteriormente a `main`.

## 2. Siguiente (plan de cierre del Hito 4)

1. [x] SPA de una página en `frontend/`: login, listas, creación y eliminación con `fetch` (HTML/CSS/JavaScript vanilla, sin frameworks ni build).
2. [x] `Dockerfile` (Python slim con versión fija, dependencias antes del código, usuario sin privilegios, `uvicorn` en `0.0.0.0:8000`, sin `.env`). **Pendiente:** ejecutar `docker build`.
3. [x] Flujo de siete pasos cubierto por pruebas con `TestClient`. **Pendiente:** validarlo en navegador/servidor Uvicorn y publicar el tag `v1.0-final`.
4. [ ] Demo de 5 minutos ensayada y evidencia guardada en `docs/evidencias/`.
5. [x] Completar fecha, revisión y firmas de este checkpoint.

## 3. Bloqueo

- **Etiqueta compartida:** `v0.2-hito2` y `v0.3-hito3` apuntan al mismo commit `29d6831`; falta confirmar con el docente si sirve como evidencia separada.
- La prueba Docker, la demo final y el tag `v1.0-final` siguen pendientes.

## 4. Guion sugerido para la demo (pendiente de ensayar, 5 minutos)

Mostrar `/health` y `/docs` → registro/login → crear tablero y tarea → filtrar/listar → probar 401/403/422 → mostrar persistencia tras reiniciar la API → enseñar la SPA y explicar Docker.

## 5. Evidencia de pruebas

Salida del 03/12/2026 en un clon limpio:

```text
$ pytest -q tests/test_hito3.py
12 passed, 1 warning in 2.70s

$ alembic upgrade head
exit code 0 (base creada)
$ alembic downgrade base
exit code 0 (base revertida)

$ pytest -q   (suite completa en main)
30 passed, 1 warning in 6.41s
```

## 6. Preguntas para el docente

1. ¿Las etiquetas `v0.2-hito2` y `v0.3-hito3` en el mismo commit acumulado son aceptables, o se requieren snapshots separados?

## 7. Compromiso del equipo

- [x] Ambos integrantes revisaron este checkpoint.
- [x] El siguiente paso tiene responsable y fecha.
- [x] El repositorio está actualizado y el tag/commit es accesible.

**Firmas:** Javier Alexander Aviles Darza JavierAlexader2001 · Leizi Astril Poot Cabrera leizipoot24  
**Fecha:** 04 / 12 / 2026
