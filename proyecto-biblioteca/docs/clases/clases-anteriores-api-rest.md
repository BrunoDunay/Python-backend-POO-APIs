# Clases anteriores · API REST de la biblioteca

El código vive en el proyecto completo: [proyecto-biblioteca/](../../).

Lo que se trabajó en las clases anteriores a la 12:

- `backend/app/api.py`: las rutas `GET /libros`, `GET /libros/{id}`, `POST`, `PUT` y `DELETE`.
- `backend/app/esquemas.py`: `LibroLeer`, `LibroCrear` y `LibroActualizar` con Pydantic.
- `backend/app/catalogo.py` y `backend/app/excepciones.py`: el catálogo y `LibroNoEncontradoError` -> 404.
- `backend/semilla.py`: antes era `main.py`; siembra autores, editoriales, libros, usuarios y préstamos.

Los modelos de SQLAlchemy están en `backend/app/modelos.py`.
