# Bitácora de la Sesión 39 — Monitoreo, Métricas de Salud (/health) y Profiling Web

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** Javier Alexander Aviles Darza  
**Matrícula:** [23531054]  
**Track:** Python/FastAPI  
**Fecha:** 10/12/2026

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu healthcheck se verá así.

La implementación cuenta con los tres endpoints solicitados. El endpoint `/health` comprueba que la base de datos esté disponible, el fallo simulado devuelve HTTP 503 y el endpoint `/api/metricas` muestra el tiempo de funcionamiento y la versión de la aplicación.

**Salida de la verificación:**

==============================================================================

VERIFICACIÓN DEL RESULTADO · 3 casos · app.py

==============================================================================

✅ 01. El servicio sano responde 200

✅ 02. El fallo simulado responde 503

✅ 03. Las métricas están disponibles

------------------------------------------------------------------------------

RESULTADO: 3/3 casos correctos. ¡Resultado logrado!



## 2. Criterios de aceptación

- [x] El servicio sano responde 200 → HTTP 200.
- [x] El fallo simulado responde 503 → HTTP 503.
- [x] Las métricas están disponibles → HTTP 200.

## 3. Mi contrato C-R-E-O

| **Elemento** | **Definición** |
|---|---|
| **Contexto** | Python 3, FastAPI y SQLite, utilizando Google Colab como entorno de desarrollo. |
| **Rol** | Actuar como desarrollador backend especializado en Python, FastAPI y monitoreo de servicios web. |
| **Especificación** | Implementar `/health` para comprobar la base de datos, devolver HTTP 200 cuando funcione y HTTP 503 cuando exista un fallo. También implementar `/api/metricas` para mostrar el tiempo de funcionamiento y la versión. |
| **Output** | Archivo `app.py` funcional, con respuestas JSON y códigos HTTP correctos, compatible con el verificador del curso. |

### Prompt que utilicé

Actúa como desarrollador backend especializado en Python y FastAPI. Ayúdame a implementar un sistema de monitoreo para una API que incluya un endpoint `/health` que compruebe la conexión con la base de datos mediante `SELECT 1`, devuelva HTTP 200 cuando el servicio esté sano y HTTP 503 cuando se simule un fallo. También crea `/api/metricas` para mostrar el tiempo de funcionamiento y la versión 1.0.0. El código debe estar en `app.py`, utilizar respuestas JSON y cumplir los criterios de verificación de la sesión 39.

## 4. Decisiones de diseño

- Elegí utilizar SQLite para comprobar que la base de datos estuviera disponible mediante una consulta sencilla `SELECT 1`.
- Validé en los endpoints los errores de conexión y el parámetro para simular un fallo. La comprobación de la base de datos se realizó mediante una función independiente.
- Si otro equipo utilizara mi API, agregaría más métricas para conocer su rendimiento y facilitar el monitoreo de su funcionamiento.

## 5. Errores, hallazgos y correcciones

- Durante la implementación revisé que cada endpoint devolviera el código HTTP y la estructura JSON solicitados.
- Aprendí que no es suficiente comprobar que la aplicación esté ejecutándose, también es necesario verificar que sus dependencias principales estén disponibles.
- La próxima vez probaría cada endpoint desde el inicio para identificar posibles errores antes de ejecutar la verificación final.

## 6. Evidencia

- **Commit:** [https://github.com/JavierAlexander2001/tecnm-desarrollo-web/edit/main/auditorias/auditoria_sesion39.md].
- **Cuaderno ejecutado:** [https://github.com/JavierAlexander2001/tecnm-desarrollo-web/blob/main/auditorias/sesion39_laboratorio.ipynb].
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion39.html

## Firma digital

**Usuario de GitHub:** JavierAlexander2001

