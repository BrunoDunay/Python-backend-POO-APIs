"use strict";

// Biblioteca Inadaptados — front sin build. Solo usa lo que dice docs/contrato-api.md.

const TAMANO_PAGINA = 10;
const CLAVE_TOKEN = "biblioteca_token";
const CLAVE_CORREO = "biblioteca_correo";

const contenido = document.getElementById("contenido");
const navegacion = document.getElementById("navegacion");
const aviso_global = document.getElementById("aviso-global");
const dialogo_baja = document.getElementById("dialogo-baja");

const estado = {
  autores: null,       // Map id -> nombre
  editoriales: null,   // Map id -> nombre
  pagina_catalogo: 0,
  autor_filtro: "",
  pagina_panel: 0,
  libro_en_edicion: null,
  mensaje_panel: null,
  turno_de_dibujo: 0,  // evita que una respuesta vieja pinte encima de una vista nueva
};

// ---------------------------------------------------------------- utilidades

function crear(etiqueta, atributos = {}, ...hijos) {
  const elemento = document.createElement(etiqueta);
  for (const [clave, valor] of Object.entries(atributos)) {
    if (valor === null || valor === undefined || valor === false) continue;
    if (clave.startsWith("on")) elemento.addEventListener(clave.slice(2), valor);
    else if (clave === "clase") elemento.className = valor;
    else elemento.setAttribute(clave, valor === true ? "" : valor);
  }
  for (const hijo of hijos.flat()) {
    if (hijo === null || hijo === undefined || hijo === false) continue;
    elemento.append(hijo instanceof Node ? hijo : String(hijo));
  }
  return elemento;
}

function leer_token() { return sessionStorage.getItem(CLAVE_TOKEN); }

function cerrar_sesion_local() {
  sessionStorage.removeItem(CLAVE_TOKEN);
  sessionStorage.removeItem(CLAVE_CORREO);
}

// Un aviso puesto justo antes de navegar se conserva en la vista siguiente y se borra en la otra.
function mostrar_aviso(texto) {
  aviso_global.textContent = texto;
  aviso_global.hidden = !texto;
  aviso_global.dataset.persistir = texto ? "si" : "";
}

function ir_a(ruta) {
  if (location.hash === ruta) dibujar();
  else location.hash = ruta;
}

// ---------------------------------------------------------------- la API

class ErrorDeApi extends Error {
  constructor(codigo, detalle) {
    super(texto_del_detalle(detalle));
    this.codigo = codigo;
    this.detalle = detalle;
    this.sesion_vencida = false;
  }
}

// Los 422 llegan como lista de errores de Pydantic; se traducen los que el front puede provocar.
function traducir_error_de_campo(error) {
  switch (error.type) {
    case "value_error": return error.msg.replace(/^Value error, /, "");
    case "string_too_long": return `Escribe como máximo ${error.ctx.max_length} caracteres.`;
    case "missing": return "Este dato es obligatorio.";
    case "int_type":
    case "int_parsing": return "Elige una opción de la lista.";
    case "string_type": return "Escribe un texto.";
    default: return error.msg;
  }
}

function texto_del_detalle(detalle) {
  if (typeof detalle === "string") return detalle;
  if (Array.isArray(detalle)) return detalle.map(traducir_error_de_campo).join(" ");
  return "Algo salió mal. Intenta otra vez.";
}

async function pedir(ruta, { metodo = "GET", json, formulario, con_token = false } = {}) {
  const opciones = { method: metodo, headers: {} };
  if (json !== undefined) {
    opciones.headers["Content-Type"] = "application/json";
    opciones.body = JSON.stringify(json);
  }
  if (formulario) opciones.body = new URLSearchParams(formulario);
  if (con_token) opciones.headers["Authorization"] = `Bearer ${leer_token()}`;

  let respuesta;
  try {
    respuesta = await fetch(ruta, opciones);
  } catch {
    throw new ErrorDeApi(0, "No hay conexión con la API. Revisa que el servidor esté encendido.");
  }
  if (respuesta.status === 204) return null;

  let cuerpo = null;
  try { cuerpo = await respuesta.json(); } catch { cuerpo = null; }

  if (!respuesta.ok) {
    const error = new ErrorDeApi(respuesta.status, cuerpo ? cuerpo.detail : null);
    if (respuesta.status === 401 && con_token) {
      // Sesión vencida o token inválido: de regreso a iniciar sesión con un aviso.
      error.sesion_vencida = true;
      cerrar_sesion_local();
      mostrar_aviso("Tu sesión venció. Inicia sesión otra vez para seguir administrando los libros.");
      ir_a("#/login");
    }
    throw error;
  }
  return cuerpo;
}

async function cargar_nombres() {
  if (estado.autores && estado.editoriales) return;
  const [autores, editoriales] = await Promise.all([pedir("/autores"), pedir("/editoriales")]);
  estado.autores = new Map(autores.map((autor) => [autor.id, autor.nombre]));
  estado.editoriales = new Map(editoriales.map((editorial) => [editorial.id, editorial.nombre]));
}

function nombre_de_autor(id) { return estado.autores.get(id) ?? `Autor ${id}`; }
function nombre_de_editorial(id) { return estado.editoriales.get(id) ?? `Editorial ${id}`; }

async function pedir_pagina(pagina, autor_id = "") {
  const parametros = new URLSearchParams({ skip: pagina * TAMANO_PAGINA, limit: TAMANO_PAGINA });
  if (autor_id) parametros.set("autor_id", autor_id);
  return pedir(`/libros?${parametros}`);
}

// ---------------------------------------------------------------- piezas de interfaz

function bloque_estado(titulo, texto, { error = false, accion = null } = {}) {
  return crear("div", { clase: error ? "estado estado-error" : "estado", role: error ? "alert" : "status" },
    crear("h2", {}, titulo),
    texto ? crear("p", {}, texto) : null,
    accion);
}

function bloque_cargando(texto) {
  return crear("div", { clase: "estado", role: "status" }, crear("p", { clase: "cargando" }, texto));
}

function paginacion(pagina, cantidad, al_cambiar) {
  return crear("nav", { clase: "paginacion", "aria-label": "Paginación" },
    crear("button", { clase: "boton boton-secundario", type: "button", disabled: pagina === 0, onclick: () => al_cambiar(pagina - 1) }, "Anterior"),
    crear("span", { clase: "pagina" }, `Página ${pagina + 1}`),
    // La API no devuelve el total: si llegaron menos de 10, ya no hay siguiente.
    crear("button", { clase: "boton boton-secundario", type: "button", disabled: cantidad < TAMANO_PAGINA, onclick: () => al_cambiar(pagina + 1) }, "Siguiente"));
}

function dibujar_navegacion(ruta) {
  navegacion.replaceChildren();
  const enlace = (destino, texto) => crear("a", { href: destino, "aria-current": ruta.startsWith(destino) ? "page" : null }, texto);
  navegacion.append(enlace("#/catalogo", "Catálogo"));
  if (leer_token()) {
    navegacion.append(
      enlace("#/panel", "Panel"),
      crear("span", { clase: "quien" }, sessionStorage.getItem(CLAVE_CORREO) || ""),
      crear("button", { type: "button", onclick: () => { cerrar_sesion_local(); mostrar_aviso("Cerraste sesión."); ir_a("#/catalogo"); } }, "Cerrar sesión"));
  } else {
    navegacion.append(enlace("#/login", "Iniciar sesión"));
  }
}

function portada_de_tela(libro) {
  return crear("div", { clase: "portada-de-tela", role: "img", "aria-label": `Portada de ${libro.nombre}` },
    crear("span", { clase: "tela-titulo" }, libro.nombre),
    crear("span", { clase: "tela-autor" }, nombre_de_autor(libro.autor_id)));
}

// La portada del libro; si no tiene, o si la imagen no carga, una portada de tela con su título.
function portada(libro) {
  if (!libro.portada) return portada_de_tela(libro);
  const imagen = crear("img", { clase: "portada", src: libro.portada, alt: `Portada de ${libro.nombre}`, loading: "lazy" });
  imagen.addEventListener("error", () => imagen.replaceWith(portada_de_tela(libro)), { once: true });
  return imagen;
}

function encabezado(titulo, subtitulo) {
  return crear("div", { clase: "encabezado-de-pagina" },
    crear("h1", {}, titulo),
    subtitulo ? crear("p", { clase: "subtitulo" }, subtitulo) : null);
}

function hero() {
  const portadas = ["el-nombre-del-viento.jpg", "rayuela.jpg", "la-casa-de-los-espiritus.webp"];
  return crear("section", { clase: "hero", "aria-label": "Bienvenida" },
    crear("div", {},
      crear("p", { clase: "hero-sobre" }, "Instituto Inadaptados"),
      crear("h2", {}, "Tu próxima lectura ", crear("i", {}, "te está esperando")),
      crear("p", {}, "Consulta el catálogo de la biblioteca sin cuenta: busca por autor y pide tu libro en el mostrador."),
      crear("button", { clase: "boton", type: "button", onclick: () => document.getElementById("catalogo-libros")?.scrollIntoView({ behavior: "smooth" }) }, "Ver el catálogo")),
    crear("div", { clase: "hero-portadas", "aria-hidden": "true" },
      portadas.map((archivo) => crear("img", { src: `/img/portadas/${archivo}`, alt: "" }))));
}

// ---------------------------------------------------------------- 1. Catálogo

async function vista_catalogo(turno) {
  contenido.replaceChildren(hero(), encabezado("Catálogo"), bloque_cargando("Cargando el catálogo…"));

  try {
    await cargar_nombres();
    const libros = await pedir_pagina(estado.pagina_catalogo, estado.autor_filtro);
    if (turno !== estado.turno_de_dibujo) return;

    const filtro = crear("select", {
      id: "filtro-autor", clase: "filtro",
      onchange: (evento) => { estado.autor_filtro = evento.target.value; estado.pagina_catalogo = 0; dibujar(); },
    }, crear("option", { value: "" }, "Todos los autores"),
      [...estado.autores].map(([id, nombre]) => crear("option", { value: id, selected: String(id) === estado.autor_filtro }, nombre)));

    const herramientas = crear("div", { clase: "herramientas" },
      crear("div", { clase: "campo" }, crear("label", { for: "filtro-autor" }, "Filtrar por autor"), filtro));

    let cuerpo;
    if (libros.length === 0) {
      if (estado.pagina_catalogo > 0) {
        cuerpo = bloque_estado("Esta página ya no tiene libros", "Llegaste al final del catálogo.", {
          accion: crear("button", { clase: "boton", type: "button", onclick: () => { estado.pagina_catalogo = 0; dibujar(); } }, "Volver a la primera página"),
        });
      } else if (estado.autor_filtro) {
        cuerpo = bloque_estado("Sin resultados", `No hay libros de ${nombre_de_autor(Number(estado.autor_filtro))} en el catálogo.`);
      } else {
        cuerpo = bloque_estado("El catálogo está vacío", "Todavía no hay libros dados de alta.");
      }
    } else {
      cuerpo = crear("ul", { clase: "lista-libros", id: "catalogo-libros" }, libros.map((libro) => crear("li", {},
        crear("a", { clase: "libro", href: `#/libro/${libro.id}` },
          portada(libro),
          crear("p", { clase: "libro-nombre" }, libro.nombre),
          crear("p", { clase: "libro-dato" }, nombre_de_autor(libro.autor_id))))));
    }

    contenido.replaceChildren(
      hero(),
      encabezado("Catálogo", "Consulta los libros de la biblioteca. No necesitas cuenta."),
      herramientas,
      cuerpo,
      (libros.length > 0 || estado.pagina_catalogo > 0)
        ? paginacion(estado.pagina_catalogo, libros.length, (nueva) => { estado.pagina_catalogo = nueva; dibujar(); })
        : null);
  } catch (error) {
    if (turno !== estado.turno_de_dibujo) return;
    contenido.replaceChildren(encabezado("Catálogo"), bloque_estado("No se pudo cargar el catálogo", error.message, { error: true }));
  }
}

// ---------------------------------------------------------------- 2. Detalle de un libro

async function vista_detalle(turno, libro_id) {
  contenido.replaceChildren(bloque_cargando("Cargando el libro…"));
  const regresar = crear("a", { href: "#/catalogo" }, "← Volver al catálogo");
  try {
    await cargar_nombres();
    const libro = await pedir(`/libros/${libro_id}`);
    if (turno !== estado.turno_de_dibujo) return;
    contenido.replaceChildren(
      crear("p", {}, regresar),
      crear("article", { clase: "detalle" },
        portada(libro),
        crear("div", {},
        crear("h1", {}, libro.nombre),
        crear("dl", {},
          crear("dt", {}, "Autor"), crear("dd", {}, nombre_de_autor(libro.autor_id)),
          crear("dt", {}, "Editorial"), crear("dd", {}, nombre_de_editorial(libro.editorial_id)),
          crear("dt", {}, "Número de libro"), crear("dd", { clase: "dato" }, libro.id)))));
  } catch (error) {
    if (turno !== estado.turno_de_dibujo) return;
    const titulo = error.codigo === 404 ? "Ese libro no existe" : "No se pudo cargar el libro";
    contenido.replaceChildren(crear("p", {}, regresar), bloque_estado(titulo, error.message, { error: true }));
  }
}

// ---------------------------------------------------------------- 3. Iniciar sesión

function campo(id, etiqueta, control) {
  return crear("div", { clase: "campo", id: `campo-${id}` },
    crear("label", { for: id }, etiqueta),
    control,
    crear("p", { clase: "mensaje-campo", id: `mensaje-${id}`, "aria-live": "polite" }));
}

function limpiar_errores(formulario) {
  formulario.querySelectorAll(".campo-invalido").forEach((elemento) => elemento.classList.remove("campo-invalido"));
  formulario.querySelectorAll(".mensaje-campo").forEach((elemento) => { elemento.textContent = ""; });
  formulario.querySelectorAll(".mensaje-formulario, .mensaje-exito").forEach((elemento) => elemento.remove());
}

function marcar_campo(id, texto) {
  const contenedor = document.getElementById(`campo-${id}`);
  if (!contenedor) return false;
  contenedor.classList.add("campo-invalido");
  document.getElementById(`mensaje-${id}`).textContent = texto;
  return true;
}

function mensaje_de_formulario(formulario, texto, clase = "mensaje-formulario") {
  formulario.prepend(crear("p", { clase, role: clase === "mensaje-formulario" ? "alert" : "status" }, texto));
}

function vista_login() {
  const formulario = crear("form", { clase: "tarjeta", novalidate: true },
    campo("correo", "Correo", crear("input", { id: "correo", name: "username", type: "email", autocomplete: "username", required: true })),
    campo("contrasena", "Contraseña", crear("input", { id: "contrasena", name: "password", type: "password", autocomplete: "current-password", required: true })),
    crear("div", { clase: "acciones" }, crear("button", { clase: "boton", type: "submit" }, "Iniciar sesión")));

  formulario.addEventListener("submit", async (evento) => {
    evento.preventDefault();
    limpiar_errores(formulario);
    const correo = formulario.username.value.trim();
    const boton = formulario.querySelector("button[type=submit]");
    boton.disabled = true;
    try {
      const respuesta = await pedir("/login", { metodo: "POST", formulario: { username: correo, password: formulario.password.value } });
      sessionStorage.setItem(CLAVE_TOKEN, respuesta.access_token);
      sessionStorage.setItem(CLAVE_CORREO, correo);
      mostrar_aviso("");
      ir_a("#/panel");
    } catch (error) {
      if (error.codigo === 422 && Array.isArray(error.detalle)) {
        for (const detalle of error.detalle) {
          const id = detalle.loc.at(-1) === "password" ? "contrasena" : "correo";
          marcar_campo(id, traducir_error_de_campo(detalle));
        }
      } else {
        mensaje_de_formulario(formulario, error.message);
      }
    } finally {
      boton.disabled = false;
    }
  });

  contenido.replaceChildren(
    encabezado("Iniciar sesión", "Solo para la bibliotecaria: con tu sesión puedes dar de alta, editar y dar de baja libros."),
    crear("div", { style: "max-width: 420px" }, formulario));
  formulario.username.focus();
}

// ---------------------------------------------------------------- 4. Panel de la bibliotecaria

async function vista_panel(turno) {
  if (!leer_token()) {
    mostrar_aviso("Inicia sesión para administrar los libros.");
    ir_a("#/login");
    return;
  }
  contenido.replaceChildren(encabezado("Panel de la bibliotecaria"), bloque_cargando("Cargando los libros…"));

  let libros;
  try {
    await cargar_nombres();
    libros = await pedir_pagina(estado.pagina_panel);
  } catch (error) {
    if (turno !== estado.turno_de_dibujo) return;
    contenido.replaceChildren(encabezado("Panel de la bibliotecaria"), bloque_estado("No se pudieron cargar los libros", error.message, { error: true }));
    return;
  }
  if (turno !== estado.turno_de_dibujo) return;

  let tabla;
  if (libros.length === 0) {
    tabla = estado.pagina_panel > 0
      ? bloque_estado("Esta página ya no tiene libros", null, {
        accion: crear("button", { clase: "boton", type: "button", onclick: () => { estado.pagina_panel = 0; dibujar(); } }, "Volver a la primera página"),
      })
      : bloque_estado("El catálogo está vacío", "Da de alta el primer libro con el formulario.");
  } else {
    const cuerpo = crear("tbody");
    for (const libro of libros) {
      const fila = crear("tr", {},
        crear("td", { clase: "miniatura" }, portada(libro)),
        crear("td", {},
          crear("div", { clase: "titulo-de-fila" }, libro.nombre),
          crear("div", { clase: "dato-de-fila" }, `#${libro.id} · ${nombre_de_editorial(libro.editorial_id)}`)),
        crear("td", {}, nombre_de_autor(libro.autor_id)),
        crear("td", {}, crear("div", { clase: "acciones" },
          crear("button", { clase: "boton boton-secundario boton-chico", type: "button", onclick: () => { estado.libro_en_edicion = libro; estado.mensaje_panel = null; dibujar(); } }, "Editar"),
          crear("button", { clase: "boton boton-peligro boton-chico", type: "button", onclick: () => dar_de_baja(libro, fila) }, "Dar de baja"))));
      cuerpo.append(fila);
    }
    tabla = crear("div", { clase: "tabla-envoltura" }, crear("table", {},
      crear("thead", {}, crear("tr", {},
        crear("th", {}, crear("span", { class: "visualmente-oculto" }, "Portada")), crear("th", {}, "Libro"), crear("th", {}, "Autor"), crear("th", {}, "Acciones"))),
      cuerpo));
  }

  contenido.replaceChildren(
    encabezado("Panel de la bibliotecaria", "Da de alta, edita o da de baja los libros del catálogo."),
    crear("div", { clase: "panel" },
      crear("section", { "aria-label": "Libros" },
        tabla,
        (libros.length > 0 || estado.pagina_panel > 0)
          ? paginacion(estado.pagina_panel, libros.length, (nueva) => { estado.pagina_panel = nueva; dibujar(); })
          : null),
      formulario_de_libro()));
}

function opciones(mapa, texto_vacio, seleccionado) {
  return [crear("option", { value: "" }, texto_vacio),
    ...[...mapa].map(([id, nombre]) => crear("option", { value: id, selected: id === seleccionado }, nombre))];
}

function formulario_de_libro() {
  const libro = estado.libro_en_edicion;
  const formulario = crear("form", { clase: "tarjeta", novalidate: true },
    crear("h2", {}, libro ? `Editar «${libro.nombre}»` : "Dar de alta un libro"),
    campo("nombre", "Nombre", crear("input", { id: "nombre", name: "nombre", type: "text", value: libro ? libro.nombre : "" })),
    campo("autor_id", "Autor", crear("select", { id: "autor_id", name: "autor_id" }, opciones(estado.autores, "Elige un autor", libro?.autor_id))),
    campo("editorial_id", "Editorial", crear("select", { id: "editorial_id", name: "editorial_id" }, opciones(estado.editoriales, "Elige una editorial", libro?.editorial_id))),
    campo("portada", "Portada (opcional)", crear("input", { id: "portada", name: "portada", type: "text", value: libro?.portada ?? "", placeholder: "/img/portadas/mi-libro.jpg o https://…" })),
    crear("div", { clase: "acciones" },
      libro ? crear("button", { clase: "boton boton-secundario", type: "button", onclick: () => { estado.libro_en_edicion = null; estado.mensaje_panel = null; dibujar(); } }, "Cancelar") : null,
      crear("button", { clase: "boton", type: "submit" }, libro ? "Guardar cambios" : "Dar de alta")));

  if (estado.mensaje_panel) mensaje_de_formulario(formulario, estado.mensaje_panel, "mensaje-exito");

  formulario.addEventListener("submit", async (evento) => {
    evento.preventDefault();
    limpiar_errores(formulario);
    const como_numero = (valor) => (valor === "" ? null : Number(valor));
    const datos = {
      nombre: formulario.nombre.value,
      autor_id: como_numero(formulario.autor_id.value),
      editorial_id: como_numero(formulario.editorial_id.value),
      portada: formulario.portada.value.trim() || null,
    };
    const boton = formulario.querySelector("button[type=submit]");
    boton.disabled = true;
    try {
      if (libro) {
        const guardado = await pedir(`/libros/${libro.id}`, { metodo: "PUT", json: datos, con_token: true });
        estado.mensaje_panel = `Se guardaron los cambios de «${guardado.nombre}».`;
      } else {
        const creado = await pedir("/libros", { metodo: "POST", json: datos, con_token: true });
        estado.mensaje_panel = `Se dio de alta «${creado.nombre}» con el número ${creado.id}.`;
      }
      estado.libro_en_edicion = null;
      dibujar();
    } catch (error) {
      if (error.sesion_vencida) return;
      mostrar_error_del_formulario(formulario, error);
      boton.disabled = false;
    }
  });
  return formulario;
}

function mostrar_error_del_formulario(formulario, error) {
  if (error.codigo === 422 && Array.isArray(error.detalle)) {
    // Cada error junto a su campo; loc dice cuál (["body", "nombre"]).
    let alguno = false;
    for (const detalle of error.detalle) alguno = marcar_campo(detalle.loc.at(-1), traducir_error_de_campo(detalle)) || alguno;
    if (!alguno) mensaje_de_formulario(formulario, error.message);
  } else if (error.codigo === 400) {
    // "No existe un autor con id 99" / "No existe una editorial con id 99"
    const campo_con_error = /editorial/i.test(error.message) ? "editorial_id" : "autor_id";
    marcar_campo(campo_con_error, error.message);
  } else if (error.codigo === 404) {
    mensaje_de_formulario(formulario, `${error.message}. Puede que otra persona lo haya dado de baja; recarga la lista.`);
  } else {
    mensaje_de_formulario(formulario, error.message);
  }
}

async function dar_de_baja(libro, fila) {
  document.querySelectorAll(".error-de-fila").forEach((elemento) => elemento.remove());
  document.getElementById("dialogo-baja-texto").textContent =
    `Vas a dar de baja «${libro.nombre}». Ya no aparecerá en el catálogo.`;
  dialogo_baja.returnValue = "";
  dialogo_baja.showModal();
  const respuesta = await new Promise((resolver) => dialogo_baja.addEventListener("close", () => resolver(dialogo_baja.returnValue), { once: true }));
  if (respuesta !== "confirmar") return;

  try {
    await pedir(`/libros/${libro.id}`, { metodo: "DELETE", con_token: true });
    if (estado.libro_en_edicion?.id === libro.id) estado.libro_en_edicion = null;
    estado.mensaje_panel = `Se dio de baja «${libro.nombre}».`;
    dibujar();
  } catch (error) {
    if (error.sesion_vencida) return;
    let texto = error.message;
    if (error.codigo === 409) {
      texto = `«${libro.nombre}» no se puede dar de baja porque hay personas que lo tienen o lo tuvieron prestado, y esos préstamos siguen registrados. (${error.message})`;
    } else if (error.codigo === 404) {
      texto = `${error.message}: ya se había dado de baja. Recarga la lista.`;
    }
    fila.after(crear("tr", { clase: "error-de-fila", role: "alert" }, crear("td", { colspan: 4 }, texto)));
  }
}

// ---------------------------------------------------------------- rutas

function dibujar() {
  const turno = ++estado.turno_de_dibujo;
  const ruta = location.hash || "#/catalogo";
  dibujar_navegacion(ruta);
  if (aviso_global.dataset.persistir) aviso_global.dataset.persistir = "";
  else { aviso_global.textContent = ""; aviso_global.hidden = true; }

  const detalle = ruta.match(/^#\/libro\/(\d+)$/);
  if (detalle) return vista_detalle(turno, detalle[1]);
  if (ruta === "#/login") return vista_login();
  if (ruta === "#/panel") return vista_panel(turno);
  return vista_catalogo(turno);
}

window.addEventListener("hashchange", dibujar);
dibujar();
