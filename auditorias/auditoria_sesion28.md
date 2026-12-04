# Bitácora de Requerimientos y Auditoría IA — Sesión 28
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Blindaje Web: Cross-Origin Resource Sharing (CORS)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Javier Alexander Aviles Darza]  
**Matrícula:** [23531054]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Encabezados manuales Access-Control-Allow-Origin  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La dificultad que encontré fue configurar correctamente los encabezados HTTP para permitir el acceso únicamente al sitio autorizado. También era necesario considerar las solicitudes OPTIONS para que el navegador pudiera realizar las peticiones correctamente.

---

## 2. Fase 2: El Científico (Ingeniería de Requerimientos C-R-E-O)

### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | Python 3.10+ y FastAPI en Google Colab, utilizando CORSMiddleware. |
| **Rol (R)** | Desarrollador web especializado en APIs RESTful y seguridad CORS. |
| **Especificación (E)** | Configurar CORSMiddleware con una lista blanca que permita el origen https://app.ejemplo.com, los métodos GET, POST y OPTIONS, y los encabezados Content-Type y Authorization. |
| **Output (O)** | Código completo de app.py, con rutas para consultar y agregar libros, configuración CORS y respuestas HTTP correctas. |

### 2.2 Prompt Estructurado
```text
Estoy trabajando con Python y FastAPI en Google Colab.

Actúa como un desarrollador web especializado en
APIs RESTful y seguridad CORS.

Necesito crear una API de libros que utilice
CORSMiddleware.

Requisitos:
- Autorizar únicamente https://app.ejemplo.com.
- Permitir los métodos GET, POST y OPTIONS.
- Permitir los encabezados Content-Type y Authorization.
- Responder correctamente las solicitudes OPTIONS.
- Los orígenes no autorizados no deben recibir
  access-control-allow-origin.
- Crear la ruta GET /api/libros para consultar libros.
- Crear la ruta POST /api/libros para agregar libros.
- Las respuestas deben cumplir con el contrato HTTP
  del laboratorio.

Entrega el código completo de app.py, con comentarios
en español y una estructura sencilla.
```

---

## 3. Código Devuelto por el Modelo
```python

%%writefile app.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="API de libros con CORS")

# Lista de orígenes autorizados
origenes_permitidos = [
    "https://app.ejemplo.com"
]

# Configuración del middleware CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=origenes_permitidos,
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"]
)

libros = []

@app.get("/api/libros")
def listar_libros():
    return {"libros": libros}

@app.post("/api/libros")
def agregar_libro(libro: dict):
    libros.append(libro)
    return {"mensaje": "Libro agregado", "libro": libro}


```

---
## Evidencia Verificador 

### 1 

==============================================================================

VERIFICACIÓN DEL RESULTADO · 3 casos · app.py

==============================================================================

✅ 01. El origen autorizado recibe permiso

✅ 02. El preflight autoriza el método

✅ 03. Un origen desconocido no recibe permiso

------------------------------------------------------------------------------

RESULTADO: 3/3 casos correctos. ¡Resultado logrado!

### 2

✅ Se usa el middleware CORS

------------------------------------------------------------------------------

RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!



## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Pruebas de peticiones pre-flight OPTIONS entre dominios

* [x] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [x] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [x] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> La primera versión no tenía configurado el middleware CORS, por lo que no cumplía con los requisitos de seguridad. Lo corregí utilizando CORSMiddleware y configurando los orígenes, métodos y encabezados permitidos. También comprobé que un origen desconocido no recibiera el permiso CORS

---
**Firma digital:** [Javier Alexander2001]
