# Bitácora de Requerimientos y Auditoría IA — Sesión 33
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Servidores ASGI / WSGI en Producción (Uvicorn / Nginx)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Javier Alexander Aviles Darza]  
**Matrícula:** [23531054]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Configuración de ejecución con múltiples workers  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La dificultad que encontré fue entender cómo configurar los workers para atender varias peticiones y cómo se relacionan Gunicorn, Uvicorn y Nginx. También me costó comprender qué configuración corresponde a cada archivo y cómo se comunican entre sí.

---

## 2. Fase 2: El Científico (Ingeniería de Requerimientos C-R-E-O)

### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | Python 3.10+, FastAPI y Google Colab. |
| **Rol (R)** | Desarrollador especializado en servidores de aplicaciones y despliegue web. |
| **Especificación (E)** | Configurar Gunicorn con la fórmula de workers 2 * multiprocessing.cpu_count() + 1, utilizar UvicornWorker, crear un proxy inverso con Nginx en el puerto 80, activar gzip, limitar el tamaño del cuerpo y arrancar la aplicación sin utilizar --reload. |
| **Output (O)** | Crear los archivos gunicorn_conf.py, nginx.conf y start.sh, con código listo para verificar en Google Colab. |

### 2.2 Prompt Estructurado
```text
Estoy trabajando con Python y FastAPI en Google Colab.

Actúa como un desarrollador especializado en servidores y despliegue de aplicaciones web.

Necesito crear tres archivos: gunicorn_conf.py, nginx.conf y start.sh.

En gunicorn_conf.py calcula los workers con la fórmula 2 * multiprocessing.cpu_count() + 1. Utiliza uvicorn.workers.UvicornWorker, configura bind en 0.0.0.0:8000 y establece un tiempo de espera.

En nginx.conf configura un proxy inverso hacia la aplicación, escucha en el puerto 80, activa gzip y limita el tamaño del cuerpo de las peticiones.

En start.sh inicia la aplicación app:app con Gunicorn usando gunicorn_conf.py. No utilices --reload porque es un modo de desarrollo.

Entrega el código completo de cada archivo, separado y listo para copiar en Google Colab. Debe cumplir con las pruebas del verificador.
```

---

## 3. Código Devuelto por el Modelo
```python
gunicorn_conf.py

import multiprocessing

workers = 2 * multiprocessing.cpu_count() + 1
worker_class = "uvicorn.workers.UvicornWorker"
bind = "0.0.0.0:8000"
timeout = 120

nginx.conf

upstream api {
    server 127.0.0.1:8000;
}

server {
    listen 80;
    server_name localhost;

    client_max_body_size 10M;

    gzip on;
    gzip_types application/json text/plain text/css application/javascript;

    location / {
        proxy_pass http://api;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}

start.sh

#!/usr/bin/env bash
set -e

exec gunicorn -c gunicorn_conf.py app:app
```

---
## Verificador Evidencia 

### 1

✅ Gunicorn usa la fórmula de workers

✅ Nginx hace proxy y limita el cuerpo

✅ Arranque de producción sin reload

------------------------------------------------------------------------------

RESULTADO: 3/3 comprobaciones correctas. ¡Resultado logrado!


### 2

✅ La fórmula de workers es la esperada

------------------------------------------------------------------------------

RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!



## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Pruebas de manejo de concurrencia y conexiones sostenidas

* [x] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [x] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [x] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> La verificación revisó que Gunicorn utilizara la fórmula correcta para calcular los workers y que Nginx tuviera configurado el proxy, gzip y el límite del cuerpo de las peticiones. También comprobó que el script de arranque utilizara Gunicorn sin --reload. No se detectaron errores en las comprobaciones realizadas.

---
**Firma digital:** [Javier Alexander2001]
