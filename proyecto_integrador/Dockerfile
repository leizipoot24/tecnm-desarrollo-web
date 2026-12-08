# Hito 4 — Imagen reproducible del proyecto.
# Versión fija de Python slim; dependencias antes que el código para cachearlas.
FROM python:3.11-slim

WORKDIR /app

# 1) Dependencias primero (cambia solo si cambia requirements.txt)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 2) Código después (sin .env ni secretos: se excluyen en .dockerignore)
COPY alembic.ini .
COPY migrations ./migrations
COPY src ./src
COPY frontend ./frontend
COPY seed.py .

# 3) Usuario sin privilegios (no corre como root)
RUN useradd -m appuser && chown -R appuser:appuser /app
USER appuser

# Base de datos SQLite dentro del contenedor (fuera del repo)
ENV DATABASE_URL=sqlite:///./proyecto.db

EXPOSE 8000

# La base nace vacía: sin `alembic upgrade head` la API responde 500 no such table.
# Por eso el contenedor aplica las migraciones antes de arrancar Uvicorn.
CMD ["sh", "-c", "alembic upgrade head && exec uvicorn src.main:app --host 0.0.0.0 --port 8000"]
