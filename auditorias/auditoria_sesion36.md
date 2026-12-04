# Bitácora de la Sesión 36 — Arquitectura Single Page Application (SPA) Ligera

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** Javier Alexander Aviles Darza  
**Matrícula:** 23531054  
**Track:** Python/FastAPI  
**Fecha:** 03/12/2026

---

## 1. Resultado al que llegué

**Resultado esperado:** Crear una SPA que permita navegar entre diferentes vistas sin recargar la página.

**Resultado obtenido:**

```text
✅ El ruteador escucha el hash y renderiza vistas
✅ La página contiene el contenedor y los enlaces
------------------------------------------------------------------------------
RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!

```

La aplicación muestra una lista de libros, permite consultar el detalle de cada libro y muestra un mensaje 404 cuando se visita una ruta que no existe.

## 2. Criterios de aceptación

- [x] El ruteador escucha el hash y renderiza vistas.
- [x] La página contiene el contenedor y los enlaces.

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | JavaScript, HTML5 y Google Colab. Se utiliza una SPA ligera sin frameworks adicionales. |
| **Rol** | Actuar como desarrollador web y ayudar a implementar un ruteador utilizando JavaScript. |
| **Especificación** | Crear las rutas `#/libros`, `#/libros/{id}` y una vista 404. Escuchar el evento `hashchange` y actualizar el contenido dentro de `#app` sin recargar la página. |
| **Output** | Crear los archivos `index.html`, `router.js` y `libros.json` con código funcional y organizado. |

### Prompt que utilicé

```text
Ayúdame a realizar la sesión 36 de Desarrollo de Aplicaciones Web.
Necesito implementar una SPA ligera utilizando JavaScript y HTML.

Debe mostrar una lista de libros, permitir consultar el detalle
de cada libro y mostrar un error 404 cuando la ruta no exista.

Utiliza hashchange y location.hash para cambiar las vistas
sin recargar la página.

Necesito los archivos index.html, router.js y libros.json.
El código debe ser sencillo y cumplir con el verificador del docente.
```

## 4. Decisiones de diseño

**¿Qué estructura elegiste y por qué?**

Elegí utilizar un archivo JSON para guardar los libros, un archivo JavaScript para controlar las rutas y un archivo HTML para mostrar la aplicación. Lo hice así para mantener el código organizado.

**¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?**

En esta actividad no utilicé una API. Validé que las rutas fueran correctas y dejé en JavaScript la búsqueda del libro y la selección de la vista que se debía mostrar.

**¿Qué cambiarías si mañana otro equipo consumiera tu API?**

Agregaría una API para consultar los libros y organizaría mejor la información para que otros equipos pudieran utilizarla fácilmente.

## 5. Errores, hallazgos y correcciones

**¿Qué caso de la verificación falló primero?**

Falló la comprobación del ruteador porque el verificador buscaba la instrucción `fetch()` en el archivo `router.js`.

**¿Qué aprendiste al corregirlo?**

Aprendí a utilizar `fetch()` para obtener los datos de un archivo JSON y mostrarlos en la página sin recargarla.

**¿Qué harías distinto la próxima vez?**

Revisaría los criterios de aceptación antes de comenzar y comprobaría cada parte del código para evitar errores en la verificación.

## 6. Evidencia

- **Commit:** [Agregar enlace al commit de GitHub]
- **Cuaderno ejecutado:** https://github.com/JavierAlexander2001/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion36.md
- **Capturas:** <img width="678" height="424" alt="image" src="https://github.com/user-attachments/assets/64d5da39-eda2-4330-81a5-70bf34a0f8d1" />

- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion36.html

---

**Firma digital:** JavierAlexander2001
