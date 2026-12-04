# Bitácora de Requerimientos y Auditoría IA — Sesión 24
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Migraciones de Base de Datos con Alembic / Phinx  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Javier Alexander Aviles Darza]  
**Matrícula:** [23531054]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Script SQL de actualización de esquema  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La dificultad que encontré fue entender cómo crear y eliminar una tabla sin afectar la configuración de la base de datos. También me costó identificar cómo organizar los cambios para poder aplicarlos y revertirlos correctamente.

---

## 2. Fase 2: El Científico (Ingeniería de Requerimientos C-R-E-O)

### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | Python 3 y SQLAlchemy con Alembic en Google Colab, utilizando SQLite. |
| **Rol (R)** | Asistente de programación especializado en Python, SQLAlchemy y migraciones de bases de datos. |
| **Especificación (E)** | Crear el modelo Libro con los campos id, titulo y anio. Configurar Alembic para crear la tabla libros con upgrade y eliminarla con downgrade. |
| **Output (O)** | Los archivos modelos.py, alembic.ini, migrations/env.py y migrations/versions/0001_crear_libros.py, con código completo y funcional. |

### 2.2 Prompt Estructurado
```textEstoy trabajando en la Sesión 24 de Desarrollo de Aplicaciones Web
con Python, SQLAlchemy, Alembic y SQLite en Google Colab.

Actúa como un asistente de programación especializado en
migraciones de bases de datos.

Necesito crear los siguientes archivos:

1. modelos.py: definir Base y el modelo Libro con los campos
id, titulo y anio.

2. alembic.ini: configurar Alembic y la conexión SQLite.

3. migrations/env.py: conectar los metadatos de Base con Alembic.

4. migrations/versions/0001_crear_libros.py: crear la tabla
libros mediante op.create_table y eliminarla mediante
op.drop_table.

La migración debe tener revision = "0001" y
down_revision = None.

Utiliza código sencillo, ordenado y que cumpla con los
requisitos del ejercicio.
```

---

## 3. Código Devuelto por el Modelo
```python
%%writefile modelos.py
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, Integer

class Base(DeclarativeBase):
    pass

class Libro(Base):
    __tablename__ = "libros"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    titulo: Mapped[str] = mapped_column(String(80), nullable=False)
    anio: Mapped[int] = mapped_column(Integer, nullable=False)


%%writefile alembic.ini
[alembic]
script_location = migrations
prepend_sys_path = .
sqlalchemy.url = sqlite:///biblioteca.db



%%writefile migrations/env.py
from alembic import context
from sqlalchemy import engine_from_config, pool
from modelos import Base

config = context.config

target_metadata = Base.metadata

def run_migrations_offline():
    url = config.get_main_option("sqlalchemy.url")

    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"}
    )

    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online():
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()



%%writefile migrations/versions/0001_crear_libros.py
from alembic import op
import sqlalchemy as sa

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        "libros",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("titulo", sa.String(length=80), nullable=False),
        sa.Column("anio", sa.Integer(), nullable=False)
    )

def downgrade():
    op.drop_table("libros")



```

---
## Evidencia Verificador

### 1

✅ El modelo Libro existe

✅ Alembic está configurado

✅ Env.py conoce los metadatos

------------------------------------------------------------------------------

RESULTADO: 3/3 comprobaciones correctas. ¡Resultado logrado!

### 2 

✅ La migración crea y revierte la tabla libros

------------------------------------------------------------------------------

RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!


## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Pruebas de actualización (upgrade) y reversión (downgrade)

* [x] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [x] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [x] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> En esta actividad no se trabajó con códigos de estado HTTP porque el objetivo fue realizar migraciones de bases de datos. Durante la revisión comprobé que Alembic tuviera configurados los metadatos del modelo y que la migración pudiera crear y eliminar correctamente la tabla libros.

---
**Firma digital:** [Javier Alexander2001]
