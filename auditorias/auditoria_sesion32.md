# Bitácora de Requerimientos y Auditoría IA — Sesión 32
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Despliegue en la Nube (Render / Codespaces) y Env Vars  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Javier Alexander Aviles Darza]  
**Matrícula:** [23531054]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Lector manual de variables de entorno .env  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La dificultad que encontré fue leer y comprobar que las variables de entorno existieran antes de iniciar la aplicación. También tenía que evitar que datos importantes, como la contraseña de la base de datos y la clave secreta, aparecieran en las respuestas de la API.

---

## 2. Fase 2: El Científico (Ingeniería de Requerimientos C-R-E-O)

### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | Python 3.10+ y FastAPI en Google Colab. |
| **Rol (R)** | Desarrollador especializado en Python, FastAPI y seguridad de aplicaciones web. |
| **Especificación (E)** | Crear una configuración mediante variables de entorno. DATABASE_URL y SECRET_KEY deben ser obligatorias. ENTORNO tendrá el valor por defecto dev y DEBUG será false. Si falta una variable obligatoria, se debe generar un error. La ruta GET /api/config solo debe mostrar información no confidencial y responder con HTTP 200.|
| **Output (O)** | Código de los archivos config.py, .env.example, .gitignore y app.py, listo para ejecutar y verificar en Google Colab. |

### 2.2 Prompt Estructurado
```text
Estoy trabajando con Python y FastAPI en Google Colab.

Actúa como un desarrollador especializado en Python, FastAPI y seguridad web.

Necesito crear los archivos config.py, .env.example, .gitignore y app.py.

Las variables DATABASE_URL y SECRET_KEY deben ser obligatorias. Si alguna falta, la aplicación debe generar un RuntimeError con un mensaje claro.

Las variables ENTORNO y DEBUG deben tener valores por defecto: dev y false, respectivamente.

Crea una ruta GET /api/config que devuelva solamente la información no confidencial, como el entorno y el estado de DEBUG. No debe mostrar la contraseña de la base de datos ni SECRET_KEY.

El archivo .env.example debe documentar las variables necesarias y .gitignore debe excluir el archivo .env.

Entrega el código completo de cada archivo, separado y listo para copiar en Google Colab. El resultado debe cumplir con las pruebas del verificador.
```

---

## 3. Código Devuelto por el Modelo
```python
%%writefile config.py
import os

def cargar_config():
    # Leer las variables obligatorias
    database_url = os.getenv("DATABASE_URL")
    secret_key = os.getenv("SECRET_KEY")

    # Comprobar que existan
    if not database_url:
        raise RuntimeError("Falta la variable DATABASE_URL")

    if not secret_key:
        raise RuntimeError("Falta la variable SECRET_KEY")

    # Leer variables opcionales con valores por defecto
    entorno = os.getenv("ENTORNO", "dev")
    debug = os.getenv("DEBUG", "false").lower() == "true"

    # Devolver la configuración
    return {
        "database_url": database_url,
        "secret_key": secret_key,
        "entorno": entorno,
        "debug": debug
    }

%%writefile .env.example
# Variables obligatorias
DATABASE_URL=
SECRET_KEY=

# Variables opcionales
ENTORNO=dev
DEBUG=false

%%writefile .gitignore
.env
__pycache__/
*.pyc
.venv/
venv/


%%writefile app.py
from fastapi import FastAPI
from config import cargar_config

# Cargar y validar la configuración
config = cargar_config()

app = FastAPI(title="Configuración segura")

# Mostrar solamente la configuración no sensible
@app.get("/api/config")
def obtener_config():
    return {
        "entorno": config["entorno"],
        "debug": config["debug"]
    }


```

---
## Evidencia Verificador 

### 1

==============================================================================

VERIFICACIÓN DEL RESULTADO · 1 casos · app.py

==============================================================================

✅ 01. La configuración no secreta se expone

------------------------------------------------------------------------------

RESULTADO: 1/1 casos correctos. ¡Resultado logrado!

### 2

✅ La configuración obligatoria falla rápido

------------------------------------------------------------------------------

RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!

### 3

✅ Variables documentadas

✅ .env fuera del repositorio

------------------------------------------------------------------------------

RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!




## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Pruebas de disponibilidad pública de endpoint en la nube

* [x] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [x] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [x] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> La primera revisión detectó que no existía el archivo .env.example, aunque el código de la aplicación ya funcionaba. Lo solucioné creando el archivo en Google Colab y comprobando que estuviera en la carpeta correcta. También revisé que la ruta /api/config no mostrara información confidencial.

---
**Firma digital:** [Javier Alexander2001]
