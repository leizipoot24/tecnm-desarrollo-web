# Bitácora de Requerimientos y Auditoría IA — Sesión 31
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Contenedorización Básica con Docker y Dockerfiles  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Javier Alexander Aviles Darza]  
**Matrícula:** [23531054]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Escribir Dockerfile manual para la aplicación web  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La dificultad que encontré fue organizar las instrucciones del Dockerfile, porque tenía que instalar primero las dependencias, copiar después el código y configurar un usuario sin privilegios para ejecutar la aplicación de forma segura.

---

## 2. Fase 2: El Científico (Ingeniería de Requerimientos C-R-E-O)

### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | Python 3.11, FastAPI y Docker en el entorno de Google Colab. |
| **Rol (R)** | Desarrollador especializado en Docker, Python y seguridad de aplicaciones web. |
| **Especificación (E)** | Crear un Dockerfile con la imagen python:3.11-slim, instalar las dependencias antes de copiar el código, crear un usuario sin privilegios llamado appuser, iniciar la API con Uvicorn en el puerto 8000 y excluir .git, __pycache__ y .env mediante .dockerignore. |
| **Output (O)** | Los archivos requirements.txt, Dockerfile y .dockerignore, completos y listos para construir una imagen segura y reproducible. |

### 2.2 Prompt Estructurado
```text
Estoy trabajando con una API de libros desarrollada en Python
y FastAPI.

Actúa como un desarrollador especializado en Docker y
seguridad de aplicaciones web.

Necesito crear los siguientes archivos:

1. requirements.txt con FastAPI y Uvicorn.
2. Un Dockerfile que utilice python:3.11-slim.
3. Instalar las dependencias antes de copiar el código
   para aprovechar la caché de Docker.
4. Crear un usuario sin privilegios llamado appuser.
5. Ejecutar la aplicación con Uvicorn en el puerto 8000.
6. Excluir .git, __pycache__ y .env mediante .dockerignore.
7. No copiar archivos secretos ni ejecutar el contenedor
   como root.

Entrega los tres archivos completos, con comentarios
en español y una estructura sencilla.
```

---

## 3. Código Devuelto por el Modelo
```python
%%writefile requirements.txt
fastapi
uvicorn[standard]



%%writefile Dockerfile
# Imagen base de Python
FROM python:3.11-slim

# Configuración de Python
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Directorio de trabajo
WORKDIR /app

# Copiar e instalar dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Crear usuario sin privilegios
RUN groupadd --system appuser && \
    useradd --system --gid appuser --create-home appuser && \
    chown appuser:appuser /app

# Copiar el código de la API
COPY . .

# Ejecutar como usuario normal
USER appuser

# Exponer el puerto
EXPOSE 8000

# Iniciar la API
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]



%%writefile .dockerignore
# Archivos y carpetas que no entran en la imagen
.git
__pycache__
*.pyc
*.pyo
.env
.venv
venv
.ipynb_checkpoints


```

---
## Evidencia Verificador 


✅ Dockerfile reproducible y sin secretos

✅ Usuario sin privilegios y arranque con uvicorn

✅ Contexto de construcción limpio

✅ Dependencias declaradas

------------------------------------------------------------------------------

RESULTADO: 4/4 comprobaciones correctas. ¡Resultado logrado!


## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Pruebas de construcción e inspección de imagen Docker

* [x] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [x] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [x] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> La parte más importante fue evitar que el contenedor se ejecutara como administrador. Para corregirlo agregué la creación del usuario appuser y la instrucción USER appuser. También configuré .dockerignore para excluir el archivo .env y otros archivos innecesarios.

---
**Firma digital:** [Javier Alexander2001]
