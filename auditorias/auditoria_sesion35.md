# Bitácora de la Sesión 35 — Renderizado Dinámico del DOM y Estado del Cliente

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Javier Alexander Aviles Darza]  
**Matrícula:** [23531054]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [03/12/2026]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu interfaz reactiva se verá así

> Pega aquí la salida de la celda de verificación (los casos en verde) o describe exactamente qué obtuviste.

```text

✅ Hay estado, render y eventos

✅ La página carga el renderizador

------------------------------------------------------------------------------

RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!


```

## 2. Criterios de aceptación

- [x] Hay estado, render y eventos
- [x] La página carga el renderizador

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | [JavaScript, HTML5 y Google Colab. Sin utilizar frameworks adicionales.] |
| **Rol** | [Actuar como desarrollador web y ayudar a crear una lista dinámica utilizando JavaScript y el DOM.] |
| **Especificación** | [Crear un estado con los libros, una función render para mostrar la lista y un evento para eliminar libros. Actualizar el estado y la interfaz sin recargar la página.] |
| **Output** | [Los archivos index.html y app.js con código funcional, organizado y fácil de entender.] |

### Prompt que utilicé

```text
Ayúdame a realizar la sesión 35 de Desarrollo de Aplicaciones Web.
Necesito crear una lista reactiva de libros utilizando JavaScript
y HTML. El estado debe guardar los libros, la función render()
debe mostrar la lista y el botón Eliminar debe quitar el libro
del estado y actualizar la página sin recargarla.

Entrega los archivos index.html y app.js con código sencillo
y que cumpla con los criterios de verificación del docente.
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
- ¿Qué cambiarías si mañana otro equipo consumiera tu API?

> Elegí utilizar un arreglo de objetos para guardar los libros con su identificador y título, porque facilita agregar o eliminar elementos.

Utilicé render() para actualizar la lista cada vez que cambia el estado.

Utilicé addEventListener para detectar los clics en los botones de eliminar.

No utilicé API porque esta actividad trabaja directamente con JavaScript y el DOM.

Si otro equipo utilizara este código, organizaría mejor las funciones para facilitar su mantenimiento y agregar nuevos libros.



## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
- No tuve errores en la verificación final. Los archivos cumplieron con los criterios solicitados.
- 
- ¿Qué aprendiste al corregirlo?
- No tuve errores en la verificación final. Los archivos cumplieron con los criterios solicitados.
- 
- ¿Qué harías distinto la próxima vez?
- Organizaría mejor el código y agregaría la opción de registrar nuevos libros, además de eliminarlos.

> 

## 6. Evidencia

- **Commit:** [https://github.com/JavierAlexander2001/tecnm-desarrollo-web/blob/main/auditorias/sesion35_laboratorio.ipynb]
- **Cuaderno ejecutado:** [https://github.com/JavierAlexander2001/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion35.md]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion35.html

---
**Firma digital:** [Usuario de GitHub]
