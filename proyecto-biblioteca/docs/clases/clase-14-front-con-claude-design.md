# Clase 14 · Integrar Claude Design con Claude Code

El front vive en [backend/app/web/](../../backend/app/web/): `index.html`, `app.js` y `estilos.css`.

## Lo que se le pidió a Claude Code

> [aquí va el comando copiado de Claude Design]
>
> Implementa ese diseño así:
> - HTML, CSS y JavaScript sin build, sin Node, sin npm y sin frameworks: backend/app/web/index.html,
>   app.js y estilos.css.
> - FastAPI los sirve con StaticFiles en http://127.0.0.1:8000/. Monta el front después de declarar
>   todas las rutas de la API, para que /libros, /login, /autores y /editoriales sigan contestando
>   JSON.
> - El JavaScript llama a la API con rutas relativas (/libros, no http://...), usando solo lo que dice
>   docs/contrato-api.md.
> - El login manda username y password como formulario a /login, guarda el token en sessionStorage y
>   lo manda como Authorization: Bearer en las rutas que escriben. Si la API responde 401, regresa a
>   iniciar sesión con un aviso.
> - Cada error de la API se muestra con su mensaje, en el lugar donde ocurrió.
> - No cambies el comportamiento de ningún endpoint. Si el diseño pide algo que la API no tiene,
>   dímelo en lugar de inventarlo.
> - Corre pytest al final: tiene que dar el mismo número de pruebas que antes.

## Cómo quedó

- Pantallas: catálogo (filtro por autor, páginas de 10, «Siguiente» se apaga si llegan menos de 10),
  detalle, iniciar sesión y panel (tabla con editar y dar de baja, formulario de alta y edición,
  confirmación antes de la baja).
- Estados: cargando, catálogo vacío, página sin resultados, 404, 422 junto al campo, 400 junto a la
  lista de autor o editorial, 409 explicado en la fila del libro y 401 de regreso al login con aviso.
- `api.py` solo ganó el `app.mount("/", StaticFiles(...))` al final; ningún endpoint cambió.
- pytest: 15 pruebas antes y 15 después.

## Lo que el diseño pide y la API no tiene

- **El total de libros**: no existe; por eso «Siguiente» se decide con «llegaron menos de 10».
- **El nombre de la bibliotecaria**: no hay un endpoint de «quién soy»; el panel muestra el correo
  con el que inició sesión.
- **Cerrar sesión**: no hay endpoint (el JWT no se puede revocar); el front solo borra el token
  de `sessionStorage`, y el token sigue siendo válido hasta que vence.
- **Préstamos en el detalle del libro**: la API no los expone; el 409 es el único lugar donde se ven.
- Los mensajes genéricos de Pydantic en los 422 llegan en inglés; el front traduce los que puede
  provocar (vacío, muy largo, falta el dato, no eligió opción).
