/* Organizador de tareas — SPA vanilla (sin frameworks ni build tools).
   Token guardado en sessionStorage (se borra al cerrar el navegador).
   Cada acción actualiza la lista con fetch, sin recargar la página. */

const API = "";
let token = sessionStorage.getItem("token") || null;
let usuario = sessionStorage.getItem("usuario") || null;
let tableroActivo = null; // id del tablero seleccionado

// ---------- Helpers ----------
const $ = (id) => document.getElementById(id);

function mostrarAviso(mensaje, tipo = "error") {
  const aviso = $("aviso");
  if (!mensaje) {
    aviso.classList.add("oculto");
    aviso.textContent = "";
    return;
  }
  aviso.textContent = mensaje;
  aviso.className = "aviso " + (tipo === "ok" ? "ok" : tipo === "info" ? "info" : "");
}

function cerrarSesion(motivo) {
  token = null;
  usuario = null;
  tableroActivo = null;
  sessionStorage.removeItem("token");
  sessionStorage.removeItem("usuario");
  $("vista-app").classList.add("oculto");
  $("vista-login").classList.remove("oculto");
  $("sesion").classList.add("oculto");
  $("lista-tableros").innerHTML = "";
  $("lista-tareas").innerHTML = "";
  if (motivo) mostrarAviso(motivo);
}

/* petición a la API: devuelve {ok, status, data} y traduce errores visibles */
async function api(ruta, opciones = {}) {
  const encabezados = { "Content-Type": "application/json", ...(opciones.headers || {}) };
  if (token) encabezados["Authorization"] = "Bearer " + token;

  let respuesta;
  try {
    respuesta = await fetch(API + ruta, { ...opciones, headers: encabezados });
  } catch {
    mostrarAviso("No se pudo conectar con el servidor. ¿Está corriendo la API?");
    return { ok: false, status: 0, data: null };
  }

  if (respuesta.status === 401) {
    cerrarSesion("Sesión expirada o no válida (401). Inicia de nuevo.");
    return { ok: false, status: 401, data: null };
  }

  let data = null;
  const texto = await respuesta.text();
  if (texto) {
    try { data = JSON.parse(texto); } catch { data = { detail: texto }; }
  }

  if (!respuesta.ok) {
    const error = data && data.error;
    const detalle = error ? error.mensaje : data && data.detail;
    let mensaje;
    if (respuesta.status === 403) {
      mensaje = "403 · No tienes permiso para acceder a ese recurso.";
    } else if (respuesta.status === 422) {
      const campos = error && Array.isArray(error.detalles)
        ? error.detalles.map((e) => `${e.campo} ${e.mensaje}`).join("; ")
        : "";
      mensaje = "422 · Datos no válidos: " + (campos || detalle || "revisa el formulario.");
    } else if (respuesta.status === 409) {
      mensaje = "409 · " + (detalle || "El usuario ya existe.");
    } else if (respuesta.status === 404) {
      mensaje = "404 · " + (detalle || "No encontrado.");
    } else {
      mensaje = `Error ${respuesta.status}: ` + (detalle || "falló la operación.");
    }
    mostrarAviso(mensaje);
    return { ok: false, status: respuesta.status, data };
  }

  return { ok: true, status: respuesta.status, data };
}

// ---------- Sesión ----------
function entrar(usuarioNombre) {
  usuario = usuarioNombre;
  sessionStorage.setItem("usuario", usuarioNombre);
  $("vista-login").classList.add("oculto");
  $("vista-app").classList.remove("oculto");
  $("sesion").classList.remove("oculto");
  $("usuario-actual").textContent = usuario;
  mostrarAviso("");
  cargarTableros();
}

$("form-login").addEventListener("submit", async (e) => {
  e.preventDefault();
  const btn = e.target.querySelector('button[type="submit"]');
  btn.disabled = true;
  const res = await api("/api/token", {
    method: "POST",
    body: JSON.stringify({ usuario: $("login-usuario").value.trim(), password: $("login-password").value }),
  });
  btn.disabled = false;
  if (res.ok) {
    token = res.data.access_token;
    sessionStorage.setItem("token", token);
    $("login-password").value = "";
    entrar($("login-usuario").value.trim());
  } else if (res.status === 401) {
    mostrarAviso("401 · Usuario o contraseña incorrectos.");
  }
});

$("btn-mostrar-registro").addEventListener("click", () => {
  $("form-login").classList.add("oculto");
  $("form-registro").classList.remove("oculto");
  mostrarAviso("");
});
$("btn-cancelar-registro").addEventListener("click", () => {
  $("form-registro").classList.add("oculto");
  $("form-login").classList.remove("oculto");
  mostrarAviso("");
});

$("form-registro").addEventListener("submit", async (e) => {
  e.preventDefault();
  const btn = e.target.querySelector('button[type="submit"]');
  btn.disabled = true;
  const res = await api("/api/registro", {
    method: "POST",
    body: JSON.stringify({ usuario: $("reg-usuario").value.trim(), password: $("reg-password").value }),
  });
  btn.disabled = false;
  if (res.ok) {
    mostrarAviso("Cuenta creada. Ahora inicia sesión.", "ok");
    $("form-registro").classList.add("oculto");
    $("form-login").classList.remove("oculto");
    $("login-usuario").value = $("reg-usuario").value.trim();
    $("reg-usuario").value = "";
    $("reg-password").value = "";
  }
});

$("btn-salir").addEventListener("click", () => cerrarSesion("Sesión cerrada."));

// ---------- Tableros (registros principales) ----------
async function cargarTableros(texto = "") {
  const ruta = texto ? `/api/tableros/buscar?texto=${encodeURIComponent(texto)}` : "/api/tableros";
  const res = await api(ruta);
  if (!res.ok) return;

  const lista = $("lista-tableros");
  lista.innerHTML = "";
  const tableros = res.data || [];
  $("sin-tableros").classList.toggle("oculto", tableros.length > 0);

  for (const t of tableros) {
    const li = document.createElement("li");
    li.className = t.id === tableroActivo ? "activo" : "";

    const info = document.createElement("div");
    info.className = "info";
    const nombre = document.createElement("span");
    nombre.className = "titulo";
    nombre.textContent = t.nombre;
    const meta = document.createElement("span");
    meta.className = "meta";
    meta.textContent = `${t.tareas_count} tarea(s)` + (t.descripcion ? ` · ${t.descripcion}` : "");
    info.append(nombre, meta);

    const der = document.createElement("div");
    der.className = "der";

    const btnVer = document.createElement("button");
    btnVer.type = "button";
    btnVer.className = "seleccionar";
    btnVer.textContent = t.id === tableroActivo ? "✓ viendo" : "ver tareas";
    btnVer.addEventListener("click", () => seleccionarTablero(t));

    der.appendChild(btnVer);
    li.append(info, der);
    lista.appendChild(li);
  }
}

$("form-tablero").addEventListener("submit", async (e) => {
  e.preventDefault();
  const nombre = $("tablero-nombre").value.trim();
  if (!nombre) return mostrarAviso("422 · El nombre del tablero es obligatorio.");
  const res = await api("/api/tableros", {
    method: "POST",
    body: JSON.stringify({ nombre, descripcion: $("tablero-descripcion").value.trim() }),
  });
  if (res.ok) {
    $("tablero-nombre").value = "";
    $("tablero-descripcion").value = "";
    mostrarAviso("Tablero creado.", "ok");
    cargarTableros();
  }
});

$("form-buscar").addEventListener("submit", (e) => {
  e.preventDefault();
  cargarTableros($("buscar-texto").value.trim());
});
$("buscar-texto").addEventListener("input", (e) => {
  if (e.target.value === "") cargarTableros();
});

// ---------- Tareas (hijos) ----------
async function seleccionarTablero(tablero) {
  tableroActivo = tablero.id;
  $("tablero-activo").textContent = `· ${tablero.nombre}`;
  $("form-tarea").classList.remove("oculto");
  $("sin-tareas").classList.add("oculto");
  await cargarTareas();
  cargarTableros($("buscar-texto").value.trim());
}

async function cargarTareas() {
  if (tableroActivo === null) return;
  const res = await api(`/api/tableros/${tableroActivo}/tareas`);
  if (!res.ok) return;

  const lista = $("lista-tareas");
  lista.innerHTML = "";
  const tareas = res.data || [];
  $("sin-tareas").classList.toggle("oculto", tareas.length > 0);

  for (const t of tareas) {
    const li = document.createElement("li");

    const info = document.createElement("div");
    info.className = "info";
    const titulo = document.createElement("span");
    titulo.className = "titulo";
    titulo.textContent = t.titulo;
    const meta = document.createElement("span");
    meta.className = "meta";
    meta.textContent = t.fecha_limite ? `límite: ${t.fecha_limite}` : "sin fecha límite";
    info.append(titulo, meta);

    const der = document.createElement("div");
    der.className = "der";

    const bEstado = document.createElement("span");
    bEstado.className = "badge " + t.estado;
    bEstado.textContent = t.estado;
    const bPrioridad = document.createElement("span");
    bPrioridad.className = "badge " + t.prioridad;
    bPrioridad.textContent = t.prioridad;

    const btnBorrar = document.createElement("button");
    btnBorrar.type = "button";
    btnBorrar.className = "peligro";
    btnBorrar.textContent = "Eliminar";
    btnBorrar.addEventListener("click", () => eliminarTarea(t));

    der.append(bEstado, bPrioridad, btnBorrar);
    li.append(info, der);
    lista.appendChild(li);
  }
}

$("form-tarea").addEventListener("submit", async (e) => {
  e.preventDefault();
  if (tableroActivo === null) return mostrarAviso("Selecciona un tablero primero.");
  const titulo = $("tarea-titulo").value.trim();
  if (!titulo) return mostrarAviso("422 · El título de la tarea es obligatorio.");

  const cuerpo = {
    titulo,
    estado: $("tarea-estado").value,
    prioridad: $("tarea-prioridad").value,
    fecha_limite: $("tarea-fecha").value || null,
  };
  const res = await api(`/api/tableros/${tableroActivo}/tareas`, {
    method: "POST",
    body: JSON.stringify(cuerpo),
  });
  if (res.ok) {
    $("tarea-titulo").value = "";
    $("tarea-fecha").value = "";
    mostrarAviso("Tarea creada.", "ok");
    await cargarTareas();
    cargarTableros($("buscar-texto").value.trim());
  }
});

async function eliminarTarea(tarea) {
  if (!confirm(`¿Eliminar la tarea "${tarea.titulo}"?`)) return;
  const res = await api(`/api/tareas/${tarea.id}`, { method: "DELETE" });
  if (res.ok || res.status === 204) {
    mostrarAviso("Tarea eliminada.", "ok");
    await cargarTareas();
    cargarTableros($("buscar-texto").value.trim());
  }
}

// ---------- Arranque ----------
(async function iniciar() {
  if (token) {
    // valida el token guardado consultando los tableros
    const res = await api("/api/tableros");
    if (res.ok) entrar(usuario || "usuario");
    else if (res.status !== 401) entrar(usuario || "usuario");
  }
})();
