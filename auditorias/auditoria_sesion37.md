# Bitácora de la Sesión 37 — Pruebas Automatizadas E2E con Postman / Newman CLI

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** Javier Alexander Aviles Darza  
**Matrícula:** 23531054  
**Track:** Python/FastAPI  
**Fecha:** 03/12/2026

---

## 1. Resultado al que llegué

**Resultado esperado:** Crear una colección de pruebas automatizadas para comprobar el funcionamiento de una API desde el registro hasta la consulta del perfil del usuario.

Salida de Newman:

```text
✅ La colección tiene aserciones y variables
✅ El entorno define la URL base
------------------------------------------------------------------------------
RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!


✅ La colección tiene al menos cinco peticiones
------------------------------------------------------------------------------
RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!


```

## 2. Criterios de aceptación

- [x] La colección tiene aserciones y variables.
- [x] El entorno define la URL base.
- [x] La colección tiene al menos cinco peticiones.

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | Python 3, FastAPI y Google Colab. Se utilizaron archivos JSON y Newman para realizar pruebas automatizadas. |
| **Rol** | Actuar como desarrollador de pruebas de software para crear una colección Postman y comprobar el funcionamiento de una API. |
| **Especificación** | Crear cinco peticiones: registro, login, creación de libro, listado de libros y consulta del perfil. Guardar el token después del login y utilizarlo en las peticiones protegidas. Validar códigos HTTP y respuestas JSON. |
| **Output** | Archivos `coleccion.json` y `entorno.json`, compatibles con Postman v2.1 y preparados para ejecutarse con Newman. |

### Prompt que utilicé

```text
Ayúdame a crear una colección Postman compatible con el esquema v2.1 para realizar pruebas automatizadas E2E de una API con FastAPI.

La colección debe tener cinco peticiones en orden:
1. Registro de usuario.
2. Inicio de sesión.
3. Crear un libro.
4. Listar libros.
5. Consultar el perfil del usuario.

El login debe guardar el token utilizando
pm.environment.set("token", ...).

Las peticiones protegidas deben utilizar
Authorization: Bearer {{token}}.

Cada petición debe incluir aserciones para validar
el código HTTP y el contenido de la respuesta JSON.

También necesito el archivo entorno.json con
la variable base_url para ejecutar las pruebas
desde Google Colab mediante Newman.
```

## 4. Decisiones de diseño

- **¿Qué estructura elegiste y por qué?**

  Elegí organizar las peticiones en una colección JSON y mantenerlas en el orden en que deben ejecutarse. También utilicé un archivo de entorno para separar la dirección de la API y el token.

- **¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?**

  Validé los códigos de respuesta HTTP y los datos recibidos en el JSON. La lógica de negocio se encarga de procesar el registro, la autenticación y las operaciones relacionadas con los libros.

- **¿Qué cambiarías si mañana otro equipo consumiera tu API?**

  Agregaría documentación más detallada de las rutas, los datos que necesita cada petición y los posibles errores para facilitar su utilización por otros desarrolladores.

## 5. Errores, hallazgos y correcciones

- **¿Qué caso de la verificación falló primero?**

  La verificación señaló que algunos elementos de la colección necesitaban ajustarse para cumplir con los requisitos establecidos.

- **¿Qué aprendiste al corregirlo?**

  Aprendí que no basta con crear las peticiones; también es necesario incluir las variables y las aserciones para comprobar las respuestas.

- **¿Qué harías distinto la próxima vez?**

  Revisaría desde el principio los criterios de aceptación y probaría cada petición por separado antes de ejecutar toda la colección con Newman.

## 6. Evidencia

- **Commit:** [https://github.com/JavierAlexander2001/tecnm-desarrollo-web/blob/main/auditorias/sesion37_laboratorio.ipynb]
- **Cuaderno ejecutado:** [https://github.com/JavierAlexander2001/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion37.md]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion37.html

---

**Firma digital:** JavierAlexander2001
