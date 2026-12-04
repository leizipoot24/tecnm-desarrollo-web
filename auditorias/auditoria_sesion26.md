# Bitácora de Requerimientos y Auditoría IA — Sesión 26
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Transacciones ACID, Aislamiento y Rollback  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Javier Alexander Aviles Darza]  
**Matrícula:** [23531054]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Bloque try/except con rollback() explicito  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La mayor dificultad fue controlar el descuento de los ejemplares y evitar que el stock quedara en números negativos. También tenía que asegurarme de que el préstamo se registrara correctamente o que se cancelara toda la operación si algo fallaba.

---

## 2. Fase 2: El Científico (Ingeniería de Requerimientos C-R-E-O)

### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | 	Estoy trabajando con Python, FastAPI, SQLAlchemy y SQLite en Google Colab.|
| **Rol (R)** | Quiero que actúes como un desarrollador experto en APIs REST y transacciones de bases de datos. |
| **Especificación (E)** | 	Necesito consultar los ejemplares de un libro y registrar préstamos. El libro 1 inicia con un ejemplar. El préstamo debe descontar el stock y guardar el registro en una sola transacción. Si no hay ejemplares, debe responder con HTTP 409 y utilizar rollback para evitar cambios. |
| **Output (O)** | 	Quiero recibir el código completo de app.py, sencillo, ordenado y funcional, que utilice commit y rollback y cumpla las pruebas originales del profesor. |

### 2.2 Prompt Estructurado
```text
Estoy trabajando con Python, FastAPI, SQLAlchemy y SQLite en Google Colab.

Quiero que actúes como un desarrollador experto en APIs REST y transacciones de bases de datos.

Necesito crear una API para controlar los préstamos de libros. La base de datos debe iniciar con el libro 1, llamado "Rayuela", con un ejemplar disponible.

La ruta GET /api/libros/{id} debe mostrar los ejemplares restantes. La ruta POST /api/prestamos debe registrar un préstamo y descontar un ejemplar en una sola transacción.

Si ya no hay ejemplares disponibles, debe responder con HTTP 409 y no modificar el stock. Debes utilizar commit y rollback para mantener la información correcta.

Quiero recibir el código completo de app.py, sencillo, ordenado y funcional, que cumpla con las pruebas originales del profesor sin modificar los verificadores.
```

---

## 3. Código Devuelto por el Modelo
```python
%%writefile app.py
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from sqlalchemy import (
    create_engine,
    Column,
    Integer,
    String,
    ForeignKey,
    update
)
from sqlalchemy.orm import declarative_base, sessionmaker

app = FastAPI(title="Biblioteca API - Prestamos")

# Conexion a SQLite
engine = create_engine(
    "sqlite:///biblioteca.db",
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False
)

Base = declarative_base()


# Modelo Libro
class Libro(Base):
    __tablename__ = "libros"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(100), nullable=False)
    ejemplares = Column(Integer, nullable=False, default=0)


# Modelo Prestamo
class Prestamo(Base):
    __tablename__ = "prestamos"

    id = Column(Integer, primary_key=True, index=True)
    libro_id = Column(Integer, ForeignKey("libros.id"), nullable=False)
    usuario = Column(String(100), nullable=False)


# Crear tablas y registrar libro inicial
def iniciar_base_datos():
    Base.metadata.create_all(bind=engine)

    with SessionLocal() as db:
        if db.query(Libro).count() == 0:
            libro = Libro(
                id=1,
                titulo="Rayuela",
                ejemplares=1
            )
            db.add(libro)
            db.commit()


# Inicializar la base de datos
iniciar_base_datos()


# Consultar ejemplares disponibles
@app.get("/api/libros/{id}")
def consultar_libro(id: int):
    with SessionLocal() as db:
        libro = db.query(Libro).filter(Libro.id == id).first()

        if libro is None:
            return JSONResponse(
                status_code=404,
                content={"error": "Libro no encontrado"}
            )

        return {
            "id": libro.id,
            "titulo": libro.titulo,
            "ejemplares": libro.ejemplares
        }


# Registrar prestamo con transaccion
@app.post("/api/prestamos", status_code=201)
def registrar_prestamo(datos: dict):
    with SessionLocal() as db:
        try:
            resultado = db.execute(
                update(Libro)
                .where(
                    Libro.id == datos["libro_id"],
                    Libro.ejemplares > 0
                )
                .values(ejemplares=Libro.ejemplares - 1)
            )

            # Si no hay ejemplares, cancelar la operacion
            if resultado.rowcount == 0:
                db.rollback()
                return JSONResponse(
                    status_code=409,
                    content={"error": "sin ejemplares"}
                )

            prestamo = Prestamo(
                libro_id=datos["libro_id"],
                usuario=datos["usuario"]
            )

            db.add(prestamo)
            db.flush()

            libro = db.query(Libro).filter(
                Libro.id == datos["libro_id"]
            ).first()

            db.commit()

            return {
                "prestamo_id": prestamo.id,
                "libro_id": libro.id,
                "quedan": libro.ejemplares
            }

        except Exception:
            db.rollback()
            raise

```

---
## Evidencia Verificador 

### 1

==============================================================================

VERIFICACIÓN DEL RESULTADO · 5 casos · app.py

==============================================================================

✅ 01. El libro inicia con un ejemplar

✅ 02. El primer préstamo se completa

✅ 03. El stock quedó en cero

✅ 04. El segundo préstamo falla con 409

✅ 05. El stock no quedó negativo

------------------------------------------------------------------------------

RESULTADO: 5/5 casos correctos. ¡Resultado logrado!

### 2

✅ La operación usa una transacción

------------------------------------------------------------------------------

RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!


## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Pruebas de aborto por falla intermedia y consistencia

* [x] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [x] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [x] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> Al principio, el problema fue asegurar que el segundo préstamo no se registrara cuando ya no había ejemplares. Lo solucioné validando el stock antes de guardar el préstamo y utilizando rollback para cancelar la operación cuando no hay disponibilidad. Así se evita que el stock quede negativo.

---
**Firma digital:** [Javier Alexander2001]
