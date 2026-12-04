# Bitácora de Requerimientos y Auditoría IA — Sesión 30
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Hito 3: API Persistente con ORM, Migraciones y Blindaje OWASP  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Javier Alexander Aviles Darza]  
**Matrícula:** [23531054]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Integración de capa de datos persistente y seguridad  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La dificultad que encontré fue conectar la API con SQLite y realizar las consultas correctamente. También me costó implementar la búsqueda segura de libros para evitar que se ejecutaran instrucciones SQL no deseadas.

---

## 2. Fase 2: El Científico (Ingeniería de Requerimientos C-R-E-O)

### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | Python 3.10+ y FastAPI en Google Colab, utilizando SQLite para guardar información de manera persistente. |
| **Rol (R)** | Desarrollador especializado en Python, FastAPI, bases de datos y seguridad de aplicaciones web.|
| **Especificación (E)** | Crear una API de libros con SQLite. Implementar POST /api/libros para registrar libros con HTTP 201, GET /api/libros para consultar libros con HTTP 200, GET /api/libros/buscar para realizar búsquedas seguras mediante consultas parametrizadas, configurar CORS para permitir https://app.ejemplo.com y crear GET /health con respuesta {"status":"ok"}. |
| **Output (O)** | Código completo de app.py, con conexión a SQLite, rutas funcionales, búsqueda segura, configuración CORS y healthcheck. |

### 2.2 Prompt Estructurado
```text
Estoy trabajando con Python y FastAPI en Google Colab.

Actúa como un desarrollador especializado en Python,
FastAPI, SQLite y seguridad de aplicaciones web.

Necesito crear una API persistente de libros que cumpla
con los siguientes requisitos:

- Utilizar SQLite para guardar los libros.
- Crear POST /api/libros para registrar libros y responder 201.
- Crear GET /api/libros para consultar los libros.
- Crear GET /api/libros/buscar para buscar libros
  mediante consultas SQL parametrizadas.
- Evitar ataques de inyección SQL.
- Configurar CORS para permitir
  https://app.ejemplo.com.
- Crear GET /health que devuelva {"status":"ok"}.
- Los datos deben conservarse después de reiniciar
  la aplicación.

Entrega el código completo de app.py, con comentarios
en español y una estructura sencilla.
El código debe cumplir con las pruebas del verificador
del profesor.
```

---

## 3. Código Devuelto por el Modelo
```python
%%writefile app.py
import sqlite3
from contextlib import closing

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel


app = FastAPI(title="Biblioteca API", version="3.0.0")



app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://app.ejemplo.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



DB_NAME = "biblioteca.db"


def conectar():
    return sqlite3.connect(DB_NAME)


def crear_tabla():
    with closing(conectar()) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS libros (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                anio INTEGER NOT NULL
            )
        """)
        conn.commit()


crear_tabla()



class Libro(BaseModel):
    titulo: str
    anio: int



@app.post("/api/libros", status_code=201)
def crear_libro(libro: Libro):
    with closing(conectar()) as conn:
        cursor = conn.execute(
            "INSERT INTO libros (titulo, anio) VALUES (?, ?)",
            (libro.titulo, libro.anio)
        )
        conn.commit()

        return {
            "id": cursor.lastrowid,
            "titulo": libro.titulo,
            "anio": libro.anio
        }



@app.get("/api/libros")
def listar_libros():
    with closing(conectar()) as conn:
        cursor = conn.execute(
            "SELECT id, titulo, anio FROM libros"
        )

        libros = [
            {
                "id": fila[0],
                "titulo": fila[1],
                "anio": fila[2]
            }
            for fila in cursor.fetchall()
        ]

        return {"libros": libros}



@app.get("/api/libros/buscar")
def buscar_libros(titulo: str):
    with closing(conectar()) as conn:
        cursor = conn.execute(
            "SELECT id, titulo, anio FROM libros WHERE titulo LIKE ?",
            (f"%{titulo}%",)
        )

        libros = [
            {
                "id": fila[0],
                "titulo": fila[1],
                "anio": fila[2]
            }
            for fila in cursor.fetchall()
        ]

        return {"libros": libros}



@app.get("/health")
def health():
    return {"status": "ok"}

```

---
## Evidencia Verificador 

### 1 

==============================================================================

VERIFICACIÓN DEL RESULTADO · 5 casos · app.py

==============================================================================

✅ 01. Crear un libro persistente

✅ 02. Listar los libros persistidos

✅ 03. La búsqueda resiste inyección

✅ 04. CORS autoriza el origen permitido

✅ 05. El healthcheck responde

------------------------------------------------------------------------------

RESULTADO: 5/5 casos correctos. ¡Resultado logrado!

### 2

✅ Hay persistencia real

✅ CORS está configurado

------------------------------------------------------------------------------

RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!


## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Batería de pruebas de penetración y estrés de datos

* [x] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [x] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [x] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> La primera implementación necesitaba asegurar que las búsquedas no ejecutaran instrucciones SQL no deseadas. Lo corregí utilizando consultas parametrizadas con signos de interrogación (?) para separar los datos ingresados de las instrucciones SQL. También comprobé que CORS permitiera el origen indicado y que el healthcheck respondiera correctamente.

---
**Firma digital:** [Javier Alexander2001]
