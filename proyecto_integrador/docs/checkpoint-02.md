# Checkpoint 02 · Cierre del Hito 2

**Equipo:** Javier Alexander Aviles Darza y Leizi Astril Poot Cabrera
**Dominio:** Tablero → Tarea  
**Sesión objetivo:** 25 · **Preparado:** 03/12/2026 (entrega retroactiva)  
**Cierre del Hito 2:** viernes 04/12/2026, 23:59 (indicación del docente)  
**Repositorio:** https://github.com/JavierAlexander2001/tecnm-desarrollo-web  
**Tag / commit:** `v0.2-hito2` · `29d6831` (commit acumulado; ver bloqueo)  
**Pruebas:** 10/10 del Hito 2 (dentro de 30/30 en `main`)  
**OpenAPI:** `http://127.0.0.1:8000/docs`

## 1. Hecho (con evidencia)

- [x] Capas separadas en `src/`: `routers/`, `services/`, `repositories/`, `schemas/`, `models/` y `core/` (configuración, sesión, seguridad y dependencias).
- [x] Registro/login con hash Argon2 y JWT (HS256, expiración corta, clave secreta fuera de Git); roles `user` y `admin`.
- [x] Autorización por propiedad: solo el dueño o un admin accede a los tableros y tareas; 401 sin token y 403 por recurso ajeno.
- [x] Diez pruebas de autenticación/autorización en verde (03/12/2026, clon limpio): **10/10**.
- [x] `docs/decisiones.md` con la página del Hito 2 (cómo se separaron las capas, dónde vive la seguridad, qué dependencias se inyectan y por qué).
- [x] Etiqueta [`v0.2-hito2`](https://github.com/JavierAlexander2001/tecnm-desarrollo-web/tree/v0.2-hito2/proyecto_integrador) empujada a GitHub.

## 2. Siguiente

1. [x] Completar fecha oficial, revisión y firmas de este checkpoint.
2. [x] Confirmar con el docente la convención de etiquetas: `v0.2-hito2` y `v0.3-hito3` apuntan al mismo commit acumulado. Confirmado el 04/12/2026: «el código en `proyecto_integrador/src`, la etiqueta: con eso se completan los tres».
3. [x] Recibir la re-verificación del Hito 2 antes del cierre del viernes 04/12/2026, 23:59.

**Fecha estimada de cierre:** 04/12/2026.

## 3. Bloqueo

- **Etiqueta compartida:** el código de los hitos 2 y 3 entró acumulado en `main`; `v0.2-hito2` y `v0.3-hito3` apuntan al mismo commit `29d6831`, por lo que la etiqueta del Hito 2 no es una fotografía exclusiva de ese hito. Se pide al docente confirmar si es aceptable o si requiere snapshots separados.
- Sin bloqueos técnicos: la suite completa corre en verde (30/30).

## 4. Demo de 3 minutos

1. Registrar usuario.
2. Iniciar sesión y obtener el token.
3. Crear y listar un tablero.
4. Probar acceso sin token → 401.
5. Intentar acceder a un recurso ajeno → 403.

## 5. Evidencia de pruebas

Salida del 03/12/2026 en un clon limpio:

```text
$ pytest -q tests/test_hito2.py
10 passed, 1 warning in 1.68s

$ pytest -q   (suite completa en main)
30 passed, 1 warning in 6.41s
```

## 6. Preguntas para el docente

1. ¿Es aceptable que `v0.2-hito2` y `v0.3-hito3` apunten al mismo commit acumulado, o se requieren snapshots separados por hito?

## 7. Compromiso del equipo

- [x] Ambos integrantes revisaron este checkpoint.
- [x] El siguiente paso tiene responsable y fecha.
- [x] El repositorio está actualizado y el tag/commit es accesible.

**Firmas:** Javier Alexander Aviles Darza JavierAlexader2001 · Leizi Astril Poot Cabrera leizipoot24  
**Fecha:** 04 / 12 / 2026
