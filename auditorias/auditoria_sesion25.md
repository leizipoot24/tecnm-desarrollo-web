# Bitácora de Requerimientos y Auditoría IA — Sesión 25
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Consultas Complejas, Joins y Carga Ansiosa (Eager Loading)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Javier Alexander Aviles Darza]  
**Matrícula:** [23531054]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Consulta SQL con INNER JOIN manual  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La dificultad fue relacionar los autores con sus libros y mostrar la información correctamente. También tenía que evitar realizar consultas innecesarias a la base de datos al obtener los libros de cada autor.

---

## 2. Fase 2: El Científico (Ingeniería de Requerimientos C-R-E-O)

### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | 	Estoy trabajando con Python, FastAPI, SQLAlchemy y SQLite en Google Colab. |
| **Rol (R)** | 	Quiero que actúes como un desarrollador experto en FastAPI y SQLAlchemy. |
| **Especificación (E)** | Necesito realizar consultas para mostrar autores con sus libros, consultar un autor específico y listar los libros. Debo utilizar selectinload para evitar el problema N+1. |
| **Output (O)** | Quiero el código completo de app.py, sencillo, ordenado y funcional, que cumpla con las pruebas originales del profesor. |

### 2.2 Prompt Estructurado
```text
Contexto:
Estoy trabajando con Python, FastAPI, SQLAlchemy y SQLite en Google Colab.

Rol:
Quiero que actúes como un desarrollador web experto en FastAPI y SQLAlchemy.

Especificación:
Necesito crear consultas para mostrar autores con sus libros, consultar un autor específico y listar todos los libros. Debo utilizar selectinload para evitar consultas innecesarias y cumplir las pruebas del profesor.

Output:
Quiero recibir el código completo de app.py, sencillo, ordenado y funcional, sin modificar los verificadores originales del profesor.
```

---

## 3. Código Devuelto por el Modelo
```python
%%writefile app.py
from fastapi import FastAPI, HTTPException
from sqlalchemy import (
    create_engine,
    Column,
    Integer,
    String,
    ForeignKey
)
from sqlalchemy.orm import (
    declarative_base,
    relationship,
    sessionmaker,
    selectinload
)

# Crear aplicacion
app = FastAPI(title="Biblioteca API")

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


# Modelo Autor
class Autor(Base):
    __tablename__ = "autores"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)

    libros = relationship(
        "Libro",
        back_populates="autor"
    )


# Modelo Libro
class Libro(Base):
    __tablename__ = "libros"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(100), nullable=False)
    autor_id = Column(
        Integer,
        ForeignKey("autores.id"),
        nullable=False
    )

    autor = relationship(
        "Autor",
        back_populates="libros"
    )


# Crear tablas y registrar datos iniciales
def iniciar_base_datos():
    Base.metadata.create_all(bind=engine)

    with SessionLocal() as db:
        if db.query(Autor).count() == 0:

            autor1 = Autor(
                nombre="Gabriel García Márquez"
            )
            autor1.libros.append(
                Libro(titulo="Cien años de soledad")
            )

            autor2 = Autor(
                nombre="Julio Cortázar"
            )
            autor2.libros.append(
                Libro(titulo="Rayuela")
            )

            db.add_all([autor1, autor2])
            db.commit()


# Inicializar al importar app.py
iniciar_base_datos()


# GET: listar autores con sus libros
@app.get("/api/autores")
def listar_autores():
    with SessionLocal() as db:
        autores = (
            db.query(Autor)
            .options(selectinload(Autor.libros))
            .order_by(Autor.id)
            .all()
        )

        return {
            "autores": [
                {
                    "id": autor.id,
                    "nombre": autor.nombre,
                    "libros": [
                        {
                            "id": libro.id,
                            "titulo": libro.titulo
                        }
                        for libro in autor.libros
                    ]
                }
                for autor in autores
            ]
        }


# GET: consultar un autor especifico
@app.get("/api/autores/{id}")
def buscar_autor(id: int):
    with SessionLocal() as db:
        autor = (
            db.query(Autor)
            .options(selectinload(Autor.libros))
            .filter(Autor.id == id)
            .first()
        )

        if autor is None:
            raise HTTPException(
                status_code=404,
                detail="Autor no encontrado"
            )

        return {
            "id": autor.id,
            "nombre": autor.nombre,
            "libros": [
                {
                    "id": libro.id,
                    "titulo": libro.titulo
                }
                for libro in autor.libros
            ]
        }


# GET: listar libros
@app.get("/api/libros")
def listar_libros():
    with SessionLocal() as db:
        libros = (
            db.query(Libro)
            .order_by(Libro.id)
            .all()
        )

        return {
            "libros": [
                {
                    "id": libro.id,
                    "titulo": libro.titulo
                }
                for libro in libros
            ]
        }


```

---
## Evidencia Verificador 

### 1 

==============================================================================

VERIFICACIÓN DEL RESULTADO · 3 casos · app.py

==============================================================================

✅ 01. Los autores llegan con sus libros

✅ 02. Un autor concreto trae sus libros

✅ 03. El listado de libros sigue disponible

------------------------------------------------------------------------------

RESULTADO: 3/3 casos correctos. ¡Resultado logrado!

### 2

✅ Se usa carga ansiosa

------------------------------------------------------------------------------

RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!


## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Prevención del problema N+1 de consultas en bucle

* [x] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [x] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [x] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> La IA no tomó en cuenta que el verificador ejecutaba la aplicación sin iniciar el evento startup, por lo que las tablas de la base de datos no se creaban y aparecía el error HTTP 500. Lo corregí inicializando la base de datos directamente al importar app.py. Después del cambio, las tres pruebas HTTP se completaron correctamente.

---
**Firma digital:** [Javier Alexander2001]
