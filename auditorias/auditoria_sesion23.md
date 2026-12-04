# Bitácora de la Sesión 23 — Operaciones CRUD Transaccionales y Async Sessions

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [leizi astril poot cabrera]  
**Matrícula:** [23531123]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [DD/MM/AAAA]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu CRUD asíncrono se verá así

> Pega aquí la salida de la celda de verificación (los casos en verde) o describe exactamente qué obtuviste.


==============================================================================

VERIFICACIÓN DEL RESULTADO · 5 casos · app.py

==============================================================================

✅ 01. Crear un libro

✅ 02. Listar los libros

✅ 03. Actualizar el libro

✅ 04. Eliminar el libro

✅ 05. El libro eliminado ya no existe

------------------------------------------------------------------------------

RESULTADO: 5/5 casos correctos. ¡Resultado logrado!

```
✅ La persistencia es asíncrona

------------------------------------------------------------------------------

RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!

## 2. Criterios de aceptación

- [x] Crear un libro → HTTP 201
- [x] Listar los libros → HTTP 200
- [x] Actualizar el libro → HTTP 200
- [x] Eliminar el libro → HTTP 204
- [x] El libro eliminado ya no existe → HTTP 404
- [x] La persistencia es asíncrona

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | Python, FastAPI y Google Colab, trabajando con operaciones de base de datos asíncronas. |
| **Rol** | La IA asumió el papel de desarrollador especializado en Python y FastAPI para ayudarme a implementar el CRUD. |
| **Especificación** | Crear las operaciones para registrar, listar, actualizar y eliminar libros, utilizando sesiones asíncronas y los códigos HTTP correspondientes.|
| **Output** | Código completo y organizado, listo para ejecutar y comprobar mediante pruebas de verificación. |

### Prompt que utilicé

```
[Ayúdame a implementar un CRUD asíncrono para administrar libros.
Necesito que permita crear, listar, actualizar y eliminar libros.
guiame y explicame paso a paso ]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
Elegí trabajar con una estructura organizada para separar las operaciones de la API y el manejo de los datos. Esto permite tener el código más ordenado y facilita encontrar y corregir errores.
- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
En la API validé los datos que se reciben para registrar o actualizar un libro. En la lógica de negocio dejé las operaciones para comprobar si el libro existe y realizar los cambios correspondientes.
- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
Agregaría una documentación más completa, mejores mensajes de error y ejemplos de cómo utilizar cada endpoint para que otros desarrolladores puedan entender y utilizar la API fácilmente.
> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
Durante la revisión fue importante comprobar que las operaciones del CRUD se ejecutaran correctamente y que los datos se guardaran mediante sesiones asíncronas.
- ¿Qué aprendiste al corregirlo?
Aprendí que no solamente se trata de crear las rutas, sino también de manejar correctamente las sesiones de base de datos y comprobar que los cambios realmente se realicen.
- ¿Qué harías distinto la próxima vez?
La próxima vez revisaría cada operación por separado antes de ejecutar todas las pruebas, para encontrar más fácilmente cualquier error y evitar que afecte a las demás operaciones.

> 

## 6. Evidencia

- **Commit:** [enlace al commit]
- **Cuaderno ejecutado:** [enlace al cuaderno en tu fork]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion23.html

---
**Firma digital:** [leizipoot24]
