# Bitácora de la Sesión 40 — Hito 4: Demostración API Full-Stack en Producción con SPA

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** Javier Alexander Aviles Darza  
**Matrícula:** [23531054]  
**Track:** Python / FastAPI  
**Fecha:** 10/12/2026

---

## 1. Resultado al que llegué

**Resultado esperado:** Se desarrolló una aplicación Biblioteca Full-Stack que integra API, base de datos SQLite, autenticación JWT, roles de usuario y administrador, configuración CORS y un cliente SPA.

**Resultado de la verificación:**

```text

==============================================================================

VERIFICACIÓN DEL RESULTADO · 9 casos · app.py

==============================================================================

✅ 01. El sistema está sano

✅ 02. Se crea un libro persistente

✅ 03. El libro se lista

✅ 04. El usuario se autentica

✅ 05. El usuario consulta su perfil

✅ 06. El usuario no entra al panel admin

✅ 07. El administrador sí entra

✅ 08. El administrador consulta el panel

✅ 09. CORS autoriza al cliente

------------------------------------------------------------------------------


✅ Cliente SPA presente
✅ El cliente consume la API
------------------------------------------------------------------------------
RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!


RESULTADO: 9/9 casos correctos. ¡Resultado logrado!
/usr/local/lib/python3.13/dist-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 29 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  return self._jws.encode(
/usr/local/lib/python3.13/dist-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 29 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  decoded = self.decode_complete(


[Pegar aquí la salida real del segundo verificador]
```

## 2. Criterios de aceptación

- [x] El sistema está sano → HTTP 200
- [x] Se crea un libro persistente → HTTP 201
- [x] El libro se lista → HTTP 200
- [x] El usuario se autentica → HTTP 200
- [x] El usuario consulta su perfil → HTTP 200
- [x] El usuario no entra al panel admin → HTTP 403
- [x] El administrador sí entra → HTTP 200
- [x] El administrador consulta el panel → HTTP 200
- [x] CORS autoriza al cliente → HTTP 200
- [x] Cliente SPA presente
- [x] El cliente consume la API

## 3. Mi contrato C-R-E-O

| **Elemento** | **Definición** |
|---|---|
| **Contexto** | Python con FastAPI, SQLite y JavaScript. Desarrollo realizado en Google Colab. |
| **Rol** | Actuar como desarrollador de software especializado en aplicaciones web, apoyando en la integración de API, base de datos, seguridad y cliente SPA. |
| **Especificación** | Crear las rutas `/health`, `/api/libros`, `/api/token`, `/api/perfil` y `/api/admin/panel`. Implementar registro y consulta de libros, autenticación JWT, roles de usuario y administrador y configuración CORS. Cumplir con los códigos HTTP establecidos en el verificador. |
| **Output** | Entregar los archivos completos `app.py`, `index.html` y `app.js`, además de cumplir con los dos verificadores del profesor. |

### Prompt que utilicé

```text
Desarrolla una aplicación Biblioteca Full-Stack utilizando
Python y FastAPI.

Integra una base de datos SQLite para registrar y consultar
libros, autenticación mediante JWT, usuarios con roles
de administrador y usuario, configuración CORS y una
ruta de salud del sistema.

Implementa las rutas solicitadas en el contrato de la
Sesión 40 y crea un cliente SPA utilizando HTML y JavaScript
con fetch para consumir la API.

Entrega los archivos app.py, index.html y app.js completos.
La implementación debe cumplir con los verificadores
proporcionados por el docente sin modificar sus códigos.
```

## 4. Decisiones de diseño

- **¿Qué estructura elegiste y por qué?**

Elegí separar la aplicación en tres archivos: `app.py` para la API y la base de datos, `index.html` para la interfaz y `app.js` para las funciones del cliente. Esto permite tener el código más organizado y facilita realizar cambios.

- **¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?**

Utilicé Pydantic para validar los datos de los libros, como el título y el año. En la lógica de la API dejé el registro en SQLite, la generación de tokens JWT y la comprobación de los permisos de cada usuario.

- **¿Qué cambiarías si mañana otro equipo consumiera tu API?**

Agregaría documentación más detallada, mejores mensajes de error y una configuración para administrar los usuarios de manera más segura. También mejoraría la organización del código para facilitar su mantenimiento.

## 5. Errores, hallazgos y correcciones

- **¿Qué caso de la verificación falló primero?**

Durante la revisión identifiqué que el cliente JavaScript también necesitaba incluir la cabecera `Authorization` para realizar las peticiones autenticadas. Por eso agregué el manejo del token JWT en el cliente SPA.

- **¿Qué aprendiste al corregirlo?**

Aprendí que no solamente es importante que la API funcione, sino que el cliente también debe enviar correctamente los datos y las credenciales necesarias para comunicarse con el servidor.

- **¿Qué harías distinto la próxima vez?**

Primero revisaría todos los requisitos del contrato y organizaría las pruebas desde el inicio. También comprobaría cada parte de la aplicación antes de integrar todo el sistema.

## 6. Evidencia

- **Commit:** [https://github.com/JavierAlexander2001/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion40.md]
- **Cuaderno ejecutado:** [https://github.com/JavierAlexander2001/tecnm-desarrollo-web/blob/main/auditorias/sesion40_laboratorio.ipynb]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion40.html

---

**Firma digital:** JavierAlexander2001
