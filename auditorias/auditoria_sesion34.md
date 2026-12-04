# Bitácora de Requerimientos y Auditoría IA — Sesión 34
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Integración Frontend: Fetch API y JavaScript Asíncrono  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Javier Alexander Aviles Darza]  
**Matrícula:** [23531054]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Petición fetch() manual con async/await en navegador  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La dificultad que encontré fue entender cómo realizar una petición con fetch y esperar la respuesta utilizando async/await. También me costó comprender que debía comprobar respuesta.ok antes de convertir los datos a JSON, para poder identificar cuando ocurre un error en la petición.



---

## 2. Fase 2: El Científico (Ingeniería de Requerimientos C-R-E-O)

### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | JavaScript, HTML5 y una API desarrollada con Python y FastAPI en Google Colab. |
| **Rol (R)** | Desarrollador frontend especializado en JavaScript asíncrono y consumo de APIs RESTful.|
| **Especificación (E)** | Desarrollador frontend especializado en JavaScript asíncrono y consumo de APIs RESTful. |
| **Output (O)** | Crear los archivos index.html y app.js, con código modular, manejo de errores y listo para verificar. |

### 2.2 Prompt Estructurado
```text
Estoy trabajando con JavaScript, HTML y una API desarrollada con FastAPI.

Actúa como un desarrollador frontend especializado en JavaScript asíncrono.

Necesito crear los archivos index.html y app.js.

El cliente debe utilizar fetch y async/await para consultar la ruta /api/libros.

Debe comprobar respuesta.ok antes de convertir la respuesta a JSON. Los libros recibidos deben mostrarse como elementos de una lista dentro del elemento HTML con id="lista".

También necesito una función que consulte /api/perfil enviando el token mediante el encabezado Authorization: Bearer.

Para enviar información mediante POST, utiliza JSON.stringify.

Maneja los errores de las peticiones y entrega el código completo de ambos archivos, listo para copiar en Google Colab y cumplir con el verificador.
```

---

## 3. Código Devuelto por el Modelo
```python
index.html

<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Biblioteca</title>
</head>
<body>
    <h1>Biblioteca</h1>
    <ul id="lista"></ul>
    <script src="app.js"></script>
</body>
</html>

app.js

async function cargarLibros() {
    const lista = document.getElementById("lista");

    try {
        const respuesta = await fetch("/api/libros");

        if (!respuesta.ok) {
            throw new Error(`HTTP ${respuesta.status}`);
        }

        const datos = await respuesta.json();

        lista.innerHTML = "";

        datos.libros.forEach(libro => {
            const elemento = document.createElement("li");
            elemento.textContent = `${libro.titulo} — ${libro.anio}`;
            lista.appendChild(elemento);
        });

    } catch (error) {
        console.error("Error al cargar los libros:", error);
        lista.textContent = "No se pudieron cargar los libros.";
    }
}

async function cargarPerfil(token) {
    const respuesta = await fetch("/api/perfil", {
        headers: {
            Authorization: `Bearer ${token}`
        }
    });

    if (!respuesta.ok) {
        throw new Error(`HTTP ${respuesta.status}`);
    }

    return await respuesta.json();
}

async function guardarLibro(libro) {
    const respuesta = await fetch("/api/libros", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(libro)
    });

    if (!respuesta.ok) {
        throw new Error(`HTTP ${respuesta.status}`);
    }

    return await respuesta.json();
}

document.addEventListener("DOMContentLoaded", cargarLibros);
```

---
## Evidencia Verificador 

✅ El cliente usa fetch, valida la respuesta y autentica

✅ La página carga el cliente

------------------------------------------------------------------------------

RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!



## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Pruebas de captura de errores de red y HTTP 4xx/5xx

* [x] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [x] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [x] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> Durante la revisión se comprobó que el cliente validara las respuestas HTTP antes de procesar los datos. También se verificó que enviara el token de autenticación y que utilizara JSON.stringify para las peticiones POST. Se agregó un bloque try/catch para controlar los errores y mostrar un mensaje cuando no se puedan cargar los libros.

---
**Firma digital:** [Javier Alexander2001]
