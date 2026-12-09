# Clase 13 · Claude Code sobre la biblioteca

El resultado vive en [proyecto-biblioteca/](../../).

## Instalación

- Iniciar sesión en claude.ai y descargar: https://claude.ai/downloads
- Claude Code en terminal: https://code.claude.com/docs/en/overview
- Extensión de VS Code: https://marketplace.visualstudio.com/items?itemName=anthropic.claude-code
- Git: https://git-scm.com/

```
git config --global user.name "Tu Nombre"
git config --global user.email "tu@correo.com"
git add -A
git commit -m "estado al cierre de la clase 12"
git log --oneline
```

## Lo que se le pidió a Claude Code, en orden

1. **Reglas del proyecto** en `CLAUDE.md`: ver [proyecto-biblioteca/CLAUDE.md](../../CLAUDE.md).
2. **Auditor**: comparar el proyecto con lo esperado al cierre de la clase 12 (login JWT, bibliotecaria
   sembrada, tandas en `GET /libros`, suite de pytest y cadena de Alembic). Entrega una tabla de estado.
3. **Correcciones**: una sola cadena de migraciones, el gafete en `POST`/`PUT`/`DELETE`, una semilla que
   se pueda correr dos veces, las tandas (`skip`, `limit`), `tests/test_api.py` y `max_length=200`.
4. **Estructura de proyecto**: `backend/app`, `alembic/`, `semilla.py`, `tests/` y `requirements.txt`.
5. **Configuración**: `.env` con pydantic-settings (`app/config.py`), una base propia para las pruebas
   (`tests/conftest.py`) e `iniciar.py` con `--desde-cero`.
6. **Contrato de la API**: `GET /autores`, `GET /editoriales`, `GET /` se mueve a `GET /salud` y
   se escribe [docs/contrato-api.md](../contrato-api.md).

## Siguiente paso: el front en Claude Design

Se le pega este prompt a Claude Design junto con `docs/contrato-api.md`:

> Diseña el front de "Biblioteca Inadaptados", una app web en español conectada a la API cuyo
> contrato te pego abajo. No inventes campos ni endpoints: usa solo los del contrato.
>
> Dos tipos de persona:
> - El lector: entra sin cuenta y consulta el catálogo.
> - La bibliotecaria: inicia sesión con correo y contraseña y administra los libros.
>
> Pantallas:
> 1. Catálogo: libros con nombre, autor y editorial (los nombres salen de /autores y /editoriales),
>    filtro por autor y paginación de 10 en 10 con "Anterior" y "Siguiente". La API no devuelve el
>    total: "Siguiente" se desactiva cuando llegan menos de 10.
> 2. Detalle de un libro.
> 3. Iniciar sesión.
> 4. Panel de la bibliotecaria: tabla de libros con editar y dar de baja, y un formulario para dar de
>    alta o editar (nombre, y autor y editorial como listas). Antes de dar de baja, pide confirmación.
>
> Estados que tienen que estar dibujados: cargando, catálogo vacío, página sin resultados, libro que
> no existe (404), datos inválidos (422, con el mensaje junto al campo), autor o editorial que no
> existe (400), libro con préstamos que no se puede borrar (409, explicado en palabras de persona) y
> sesión vencida (401: regresa a iniciar sesión con un aviso).
>
> Estilo: limpio y legible, para usarse en el mostrador de una biblioteca, en computadora y en
> celular. Colores: azul marino #26336c, celeste #3eb7ea, amarillo #e7e000 solo como acento, fondo
> hueso #f4f1ea. Tipografías: Raleway para textos y Source Code Pro para datos.
>
> El prototipo tiene que ser navegable entre pantallas, con datos de ejemplo del contrato (Pedro
> Páramo, Juan Rulfo, Fondo de Cultura Económica).
