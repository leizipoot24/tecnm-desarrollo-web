# Bitácora de Requerimientos y Auditoría IA — Sesión 21
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Fundamentos de Persistencia: SQLite / PostgreSQL y Drivers  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Leizi Astril Poot Cabrera]  
**Matrícula:** [23531123]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Conexión manual y ejecución de sentencias SQL  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> 
La dificultad que encontré fue conectar correctamente FastAPI con SQLite para guardar los libros. También tuve que aprender cómo crear la tabla, insertar los datos y consultarlos. Al principio tuve problemas porque el archivo app.py no se encontraba y la base de datos no tenía creada la tabla libros.
---

## 2. Fase 2: El Científico (Ingeniería de Requerimientos C-R-E-O)

### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
Elemento C-R-E-O
Definición Técnica
|Contexto (C)|Se utilizó Python con FastAPI y SQLite en Google Colab.|
|Rol (R)|Desarrollador encargado de crear una API que guarde y consulte libros en una base de datos.|
|Especificación (E)|Crear automáticamente la tabla libros, insertar registros mediante POST y consultar los libros mediante GET.|
|Output (O)|Archivo app.py funcional, respuestas JSON y datos guardados en biblioteca.db.|

### 2.2 Prompt Estructurado
```text
[ayudame a realizar una actividad guiandome y explicando paso a paso  lo que estoy haciendo|
```

---

## 3. Código Devuelto por el Modelo
```python
# Código devuelto por el LLM
```
%%writefile app.py
from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3
import os

app = FastAPI(title="Tus libros sobrevivirán al reinicio")

DATABASE = "/content/biblioteca.db"


class Libro(BaseModel):
    titulo: str
    anio: int


def conectar():
    conexion = sqlite3.connect(DATABASE)
    conexion.row_factory = sqlite3.Row
    return conexion


def crear_tabla():
    conexion = conectar()
    conexion.execute("""
        CREATE TABLE IF NOT EXISTS libros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            anio INTEGER NOT NULL
        )
    """)
    conexion.commit()
    conexion.close()


crear_tabla()


@app.post("/api/libros", status_code=201)
def agregar_libro(libro: Libro):
    conexion = conectar()

    cursor = conexion.execute(
        "INSERT INTO libros (titulo, anio) VALUES (?, ?)",
        (libro.titulo, libro.anio)
    )

    conexion.commit()

    resultado = {
        "id": cursor.lastrowid,
        "titulo": libro.titulo,
        "anio": libro.anio
    }

    conexion.close()
    return resultado


@app.get("/api/libros")
def listar_libros():
    conexion = conectar()

    filas = conexion.execute(
        "SELECT id, titulo, anio FROM libros ORDER BY id"
    ).fetchall()

    libros = [dict(fila) for fila in filas]

    conexion.close()
    return {"libros": libros}
---
##  VERIFICACIÓN DEL RESULTADO · 3 casos · app.py

==============================================================================

✅ 01. La base inicia sin libros

✅ 02. El libro se inserta en SQLite

✅ 03. El listado lee la base

------------------------------------------------------------------------------

## RESULTADO: 3/3 casos correctos. ¡Resultado logrado!

✅ La fila existe en el archivo SQLite

------------------------------------------------------------------------------
RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!


## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Pruebas de recuperación ante desconexión de DB

* [x] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [x] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [x] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
>
>Al principio no se estaba encontrando el archivo app.py y tampoco existía la tabla libros en la base de datos. Esto provocaba que las pruebas no pudieran ejecutarse correctamente. Para solucionarlo, volví a crear el archivo en la ubicación correcta y agregué la creación automática de la tabla al iniciar la aplicación. También utilicé consultas parametrizadas para evitar insertar los datos directamente en las sentencias SQL.

---
**Firma digital:** [Usuario de GitHub]
