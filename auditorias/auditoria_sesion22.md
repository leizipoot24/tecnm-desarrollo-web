# Bitácora de Requerimientos y Auditoría IA — Sesión 22
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Modelado Relacional (1:1, 1:N, N:M) con ORMs  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Leizi Astril Poot Cabrera]  
**Matrícula:** [23531123]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Definición de tablas relacionales en código  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La dificultad que encontré fue relacionar correctamente los autores con sus libros y validar que los datos estuvieran completos. También era necesario comprobar que cada libro perteneciera a un autor registrado. Hacerlo manualmente puede ser más complicado porque se deben controlar las relaciones entre las tablas.

---

## 2. Fase 2: El Científico (Ingeniería de Requerimientos C-R-E-O)

### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
|Elemento Mi definición| |Contexto| Se trabajará con Python, FastAPI y SQLAlchemy en Google Colab, utilizando SQLite como base de datos. |Rol| La IA debe actuar como asistente de programación y ayudarme a crear los modelos y las relaciones entre autores y libros. |Especificación |Crear los modelos Autor y Libro con una relación de uno a muchos (1:N). Implementar las rutas para registrar autores, agregar libros, consultar un autor con sus libros y mostrar todos los libros. También validar que el autor exista antes de registrar un libro y utilizar los códigos HTTP solicitados. |Output| Obtener el código completo del archivo app.py, con los modelos, las relaciones ORM y los endpoints funcionando, además del diagrama entidad-relación y la bitácora de auditoría.

### 2.2 Prompt Estructurado
```text
[ayudame a realizar esta actividad guiandome paso a paso y explicame como hacerlo]
```

---

## 3. Código Devuelto por el Modelo
```python
# Código devuelto por el LLM
```
%%writefile app.py

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship, sessionmaker, Session
from pydantic import BaseModel, ConfigDict

# Configuración de la base de datos
DATABASE_URL = "sqlite:///./biblioteca.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

app = FastAPI(title="API de Autores y Libros")


# MODELOS DE LA BASE DE DATOS

class Autor(Base):
    __tablename__ = "autores"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)

    # Relación de un autor con muchos libros
    libros = relationship(
        "Libro",
        back_populates="autor",
        cascade="all, delete-orphan"
    )


class Libro(Base):
    __tablename__ = "libros"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String, nullable=False)
    anio = Column(Integer, nullable=False)

    autor_id = Column(
        Integer,
        ForeignKey("autores.id"),
        nullable=False
    )

    # Relación del libro con su autor
    autor = relationship("Autor", back_populates="libros")


# CREACIÓN DE LAS TABLAS
Base.metadata.create_all(bind=engine)


# ESQUEMAS DE PYDANTIC

class AutorCrear(BaseModel):
    nombre: str


class LibroCrear(BaseModel):
    titulo: str
    anio: int


class LibroRespuesta(BaseModel):
    id: int
    titulo: str
    anio: int
    autor_id: int

    model_config = ConfigDict(from_attributes=True)


class LibroResumen(BaseModel):
    id: int
    titulo: str

    model_config = ConfigDict(from_attributes=True)


class AutorRespuesta(BaseModel):
    id: int
    nombre: str
    libros: list[LibroResumen]

    model_config = ConfigDict(from_attributes=True)


class ListaLibros(BaseModel):
    libros: list[LibroResumen]


# CONEXIÓN CON LA BASE DE DATOS

def obtener_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ENDPOINT PARA CREAR AUTORES

@app.post(
    "/api/autores",
    response_model=dict,
    status_code=201
)
def crear_autor(datos: AutorCrear, db: Session = Depends(obtener_db)):
    nuevo_autor = Autor(nombre=datos.nombre)

    db.add(nuevo_autor)
    db.commit()
    db.refresh(nuevo_autor)

    return {
        "id": nuevo_autor.id,
        "nombre": nuevo_autor.nombre
    }


# ENDPOINT PARA AGREGAR LIBROS A UN AUTOR

@app.post(
    "/api/autores/{autor_id}/libros",
    response_model=LibroRespuesta,
    status_code=201
)
def crear_libro(
    autor_id: int,
    datos: LibroCrear,
    db: Session = Depends(obtener_db)
):
    autor = db.query(Autor).filter(Autor.id == autor_id).first()

    if autor is None:
        raise HTTPException(
            status_code=404,
            detail="Autor no encontrado"
        )

    nuevo_libro = Libro(
        titulo=datos.titulo,
        anio=datos.anio,
        autor_id=autor_id
    )

    db.add(nuevo_libro)
    db.commit()
    db.refresh(nuevo_libro)

    return nuevo_libro


# ENDPOINT PARA CONSULTAR UN AUTOR Y SUS LIBROS

@app.get(
    "/api/autores/{autor_id}",
    response_model=AutorRespuesta
)
def consultar_autor(autor_id: int, db: Session = Depends(obtener_db)):
    autor = db.query(Autor).filter(Autor.id == autor_id).first()

    if autor is None:
        raise HTTPException(
            status_code=404,
            detail="Autor no encontrado"
        )

    return autor


# ENDPOINT PARA LISTAR TODOS LOS LIBROS

@app.get(
    "/api/libros",
    response_model=ListaLibros
)
def listar_libros(db: Session = Depends(obtener_db)):
    libros = db.query(Libro).all()

    return {"libros": libros}
---
## VERIFICACIÓN DEL RESULTADO · 4 casos · app.py

==============================================================================

✅ 01. Se crea el autor

✅ 02. Se crea el libro asociado

✅ 03. El autor devuelve sus libros

✅ 04. El listado de libros funciona

------------------------------------------------------------------------------

RESULTADO: 4/4 casos correctos. ¡Resultado logrado!

✅ La relación ORM está declarada

------------------------------------------------------------------------------

RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!

## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Pruebas de integridad referencial y cascadas

* [x] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [x] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [x] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
>
La IA no había considerado qué respuesta debía mostrar cuando se intentaba registrar un libro con un autor que no existía. Para corregirlo agregué una validación que comprueba si el autor está registrado y, si no existe, devuelve el código HTTP 404 (Not Found). Así evito guardar libros sin un autor válido.

---
**Firma digital:** [leizipoot24]
