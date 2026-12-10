# Bitácora de la Sesión 38 — Tareas en Segundo Plano (Background Tasks) Asíncronas

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** Javier Alexander Aviles Darza  
**Matrícula:** [23531054]  
**Track:** Python/FastAPI  
**Fecha:** 09/12/2026

---

## 1. Resultado al que llegué

**Resultado esperado:** Implementar una API que permita registrar reportes en segundo plano y consultar su estado mediante un identificador.

La implementación utiliza FastAPI y BackgroundTasks. El servidor acepta el reporte, responde con HTTP 202 y posteriormente guarda el correo en el archivo `reportes.log`.

**Resultado obtenido:**

```text
==============================================================================
VERIFICACIÓN DEL RESULTADO · 3 casos · app.py
==============================================================================
✅ 01. El reporte se acepta de inmediato
✅ 02. La tarea se consulta por id
✅ 03. Una tarea inexistente es 404
------------------------------------------------------------------------------
RESULTADO: 3/3 casos correctos. ¡Resultado logrado!


✅ El trabajo quedó registrado en el log
------------------------------------------------------------------------------
RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!

✅ Se usa BackgroundTasks
------------------------------------------------------------------------------
RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!

```

**Contenido de reportes.log:**

```text
ana@ejemplo.com
```

## 2. Criterios de aceptación

- [x] El reporte se acepta de inmediato → HTTP 202.
- [x] La tarea se consulta por id → HTTP 200.
- [x] Una tarea inexistente es 404 → HTTP 404.
- [x] El trabajo quedó registrado en el log.
- [x] Se usa BackgroundTasks.

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
|---|---|
| **Contexto** | Python con FastAPI y Pydantic, ejecutado en Google Colab. |
| **Rol** | Actuar como desarrollador backend especializado en FastAPI y tareas en segundo plano. |
| **Especificación** | Crear POST `/api/reportes` para recibir un correo y responder HTTP 202. Utilizar BackgroundTasks para guardar el correo en reportes.log. Crear GET `/api/reportes/{tarea_id}` para consultar el estado con HTTP 200 o devolver HTTP 404 si no existe. |
| **Output** | Archivo app.py completo, funcional y compatible con el verificador del profesor. |

### Prompt que utilicé

```text
Implementa una API utilizando Python y FastAPI para
procesar reportes en segundo plano mediante BackgroundTasks.

Debe tener un POST /api/reportes que reciba un correo
y responda HTTP 202 con un identificador y estado
en_proceso.

La tarea debe guardar el correo en reportes.log y
actualizar su estado a completado.

También debe tener un GET /api/reportes/{tarea_id}
que responda HTTP 200 si existe y HTTP 404 si no existe.

El código debe cumplir con los casos del verificador
proporcionado por el profesor.
```

## 4. Decisiones de diseño

- Elegí utilizar un diccionario para almacenar los identificadores y estados de las tareas, porque es una forma sencilla de consultarlos.
- Utilicé un archivo llamado reportes.log para guardar los correos procesados.
- En la API recibí el correo como una cadena de texto y dejé el procesamiento para la función que se ejecuta en segundo plano.
- Si otro equipo utilizara mi API, agregaría una base de datos para conservar los estados de las tareas y permitir consultas más completas.

## 5. Errores, hallazgos y correcciones

- El primer problema apareció al utilizar EmailStr, porque faltaba instalar la dependencia email-validator.
- Para solucionarlo cambié EmailStr por str, ya que el contrato no requería una validación específica del correo electrónico.
- Aprendí que BackgroundTasks permite ejecutar una función después de enviar la respuesta al cliente.
- La próxima vez revisaría primero las dependencias necesarias para evitar errores durante la ejecución del verificador.

## 6. Evidencia

- **Commit:** [https://github.com/JavierAlexander2001/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion38.md]
- **Cuaderno ejecutado:** [https://github.com/JavierAlexander2001/tecnm-desarrollo-web/blob/main/auditorias/sesion38_laboratorio.ipynb]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion38.html

---

**Firma digital:** JavierAlexander2001
