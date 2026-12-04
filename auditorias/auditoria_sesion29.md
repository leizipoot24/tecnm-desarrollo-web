# Bitácora de Requerimientos y Auditoría IA — Sesión 29
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Protección Anti-CSRF y Cookies HttpOnly / SameSite  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Javier AlexanderAviles Darza]  
**Matrícula:** [23531054]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Manejador de tokens CSRF en formularios  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La dificultad que encontré fue validar el token CSRF en las peticiones HTTP, porque debía comprobar que el token enviado coincidiera con el de la sesión antes de permitir cerrar sesión.

---

## 2. Fase 2: El Científico (Ingeniería de Requerimientos C-R-E-O)

### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | FastAPI 0.110+ con Python 3.10+ en Google Colab. |
| **Rol (R)** | 

Desarrollador especializado en APIs RESTful, autenticación y seguridad web. |
| **Especificación (E)** | Configurar cookies HttpOnly y SameSite=Lax. Crear login para el usuario ana con contraseña secreta, generar un token CSRF por sesión y solicitarlo mediante el encabezado X-CSRF-Token al cerrar sesión. Sin token válido debe responder HTTP 403 y con token correcto HTTP 204. |
| **Output (O)** | Código completo de app.py, con comentarios en español, rutas funcionales y respuestas HTTP correctas. |

### 2.2 Prompt Estructurado
```text
Actúa como un desarrollador especializado en seguridad web
y protección contra ataques CSRF.

Necesito crear una API que permita:

- Iniciar sesión con el usuario ana y contraseña secreta.
- Crear una cookie HttpOnly y SameSite=Lax.
- Obtener un token CSRF mediante GET /api/csrf.
- Proteger POST /api/logout utilizando el encabezado
  X-CSRF-Token.
- Responder HTTP 403 si el token falta o es incorrecto.
- Responder HTTP 204 cuando el token sea correcto.
- Eliminar la sesión y la cookie al cerrar sesión.

Entrega el código completo de app.py, con comentarios
en español y una estructura sencilla.
```

---

## 3. Código Devuelto por el Modelo
```python

%%writefile app.py
from fastapi import FastAPI, Request, Response
from fastapi import HTTPException
import secrets
import hmac

app = FastAPI(title="API protegida contra CSRF")

# Almacenamiento sencillo de sesiones en memoria
sesiones = {}

# Iniciar sesión
@app.post("/api/login")
def login(datos: dict, response: Response):

    usuario = datos.get("usuario")
    password = datos.get("password")

    # Comprobar los datos del usuario
    if usuario != "ana" or password != "secreta":
        raise HTTPException(
            status_code=401,
            detail="Usuario o contraseña incorrectos"
        )

    # Crear identificador y token de sesión
    session_id = secrets.token_urlsafe(32)
    csrf_token = secrets.token_urlsafe(32)

    sesiones[session_id] = {
        "usuario": usuario,
        "csrf_token": csrf_token
    }

    # Crear cookie protegida
    response.set_cookie(
        key="session",
        value=session_id,
        httponly=True,
        samesite="lax"
    )

    return {"mensaje": "Sesion iniciada"}

# Obtener token CSRF
@app.get("/api/csrf")
def obtener_csrf(request: Request):

    session_id = request.cookies.get("session")

    # Comprobar que exista una sesión
    if not session_id or session_id not in sesiones:
        raise HTTPException(
            status_code=401,
            detail="Sesion no valida"
        )

    return {
        "csrf_token": sesiones[session_id]["csrf_token"]
    }

# Cerrar sesión
@app.post("/api/logout")
def logout(request: Request, response: Response):

    session_id = request.cookies.get("session")
    csrf_recibido = request.headers.get("X-CSRF-Token")

    # Comprobar que exista una sesión
    if not session_id or session_id not in sesiones:
        raise HTTPException(
            status_code=403,
            detail="Sesion no valida"
        )

    # Comprobar el token CSRF
    csrf_correcto = sesiones[session_id]["csrf_token"]

    if not csrf_recibido or not hmac.compare_digest(
        csrf_recibido,
        csrf_correcto
    ):
        raise HTTPException(
            status_code=403,
            detail="Token CSRF incorrecto"
        )

    # Eliminar la sesión
    del sesiones[session_id]

    # Eliminar la cookie del navegador
    response.delete_cookie(
        key="session",
        httponly=True,
        samesite="lax"
    )

    return Response(status_code=204)
```

---
## Evidencia verificador 

==============================================================================

VERIFICACIÓN DEL RESULTADO · 4 casos · app.py

==============================================================================

✅ 01. El login emite una cookie HttpOnly y SameSite

✅ 02. El logout sin token se rechaza

✅ 03. El token CSRF se obtiene

✅ 04. El logout con token funciona

------------------------------------------------------------------------------

RESULTADO: 4/4 casos correctos. ¡Resultado logrado!


## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Pruebas de falsificación de peticiones entre sitios

* [x] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [x] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [x] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> La primera versión no comprobaba el token CSRF al cerrar sesión. Lo corregí agregando una validación del encabezado X-CSRF-Token y comprobando que coincidiera con el token guardado en la sesión. También agregué la eliminación de la cookie al cerrar sesión.

---
**Firma digital:** [Javier Alexander2001]
