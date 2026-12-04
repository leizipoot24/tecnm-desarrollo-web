# Checkpoint 01 · Cierre del Hito 1

**Equipo:** Javier Alexander Aviles Darza y Leizi Astril Poot Cabrera
**Dominio:** Tablero → Tarea  
**Sesión objetivo:** 15 · **Preparado:** 03/12/2026 (entrega retroactiva)  
**Cierre del Hito 1:** viernes 04/12/2026, 23:59 (indicación del docente)  
**Repositorio:** https://github.com/JavierAlexander2001/tecnm-desarrollo-web  
**Tag / commit:** `v0.1-hito1` · `8e90d12`  
**Pruebas:** 8/8 del Hito 1 (dentro de 30/30 en `main`)  
**OpenAPI:** `http://127.0.0.1:8000/docs`

## 1. Hecho (con evidencia)

- [x] API en memoria con dos entidades relacionadas (Tablero → Tarea), DTOs de Pydantic, validación de campos y sobre de errores uniforme `{"error":{"codigo":"...","mensaje":"..."}}`; evidencia: tag [`v0.1-hito1`](https://github.com/JavierAlexander2001/tecnm-desarrollo-web/tree/v0.1-hito1/proyecto_integrador), commit `8e90d12`.
- [x] Ocho pruebas HTTP en verde. El snapshot del tag se volvió a ejecutar el 03/12/2026 en un clon limpio: **8/8**.
- [x] Contrato OpenAPI visible en `/docs` y `/openapi.json`: `/health` más las seis rutas de tableros/tareas.
- [x] `/health` responde `200 {"status":"ok"}`; los casos 201, 422, 404, 204 y 405 están cubiertos por las ocho pruebas.
- [x] README de esa versión con instalación, endpoints y salida de pruebas.
- [x] `docs/decisiones.md` con la página del Hito 1 (qué se construyó, decisión de diseño, trade-off y siguiente paso).

**Nota sobre la evidencia histórica:** el README dentro del tag `v0.1-hito1` muestra un nombre de integrante distinto del registrado actualmente en `main`. El snapshot se conserva sin reescribir; la diferencia se explica al docente.

## 2. Siguiente

1. [x] Completar fecha oficial, revisión y firmas de este checkpoint.
2. [x] Confirmar con el docente que la etiqueta `v0.1-hito1` (línea histórica distinta de `main`) sirve como evidencia del Hito 1. Confirmado el 04/12/2026: «el código en `proyecto_integrador/src`, la etiqueta: con eso se completan los tres».
3. [x] Recibir la re-verificación del Hito 1 antes del cierre del viernes 04/12/2026, 23:59.

**Fecha estimada de cierre:** 04/12/2026.

## 3. Bloqueo

- La etiqueta `v0.1-hito1` apunta a una línea histórica distinta del `main` actual; se pide confirmación docente de que esa etiqueta y su commit sirven como evidencia.
- Sin bloqueos técnicos: la suite corre en verde desde un clon limpio.

## 4. Demo de 3 minutos

1. Abrir `/docs`.
2. Crear un tablero.
3. Crear y listar una tarea.
4. Provocar un 422 y mostrar el sobre de error.
5. Eliminar la tarea y mostrar el 404 al consultarla.
6. Cerrar con la salida de las ocho pruebas.

## 5. Evidencia de pruebas

Salida del 03/12/2026 en un clon limpio:

```text
$ pytest -q tests/test_hito1.py
8 passed, 1 warning in 1.69s

$ (snapshot v0.1-hito1 · commit 8e90d12) pytest -q
8 passed, 1 warning in 0.81s

$ pytest -q   (suite completa en main)
30 passed, 1 warning in 6.41s
```

## 6. Preguntas para el docente

1. ¿La etiqueta `v0.1-hito1`, en una línea histórica distinta de `main`, sirve como evidencia del Hito 1?
2. ¿Procede corregir el nombre dentro del README de ese snapshot o se conserva como quedó en su fecha?

## 7. Compromiso del equipo

- [x] Ambos integrantes revisaron este checkpoint.
- [x] El siguiente paso tiene responsable y fecha.
- [x] El repositorio está actualizado y el tag/commit es accesible.

**Firmas:** Javier Alexander Aviles Darza JavierAlexader2001 · Leizi Astril Poot Cabrera leizipoot24  
**Fecha:** 04 / 12 / 2026
