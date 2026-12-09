# Clase 12 · Alembic y seguridad

El código vive en [proyecto-biblioteca/](../../).

## Alembic

Ya aplicado en `proyecto-biblioteca/backend/` (se corre desde esa carpeta):

```
pip install alembic
alembic init alembic
```

Receta para regenerar la base:

```
alembic downgrade base
alembic upgrade head
python semilla.py
```

La cadena que quedó en `backend/alembic/versions/`:

- `0001_esquema_de_la_biblioteca.py`: autores, editoriales, libros, usuarios y préstamos.
- `0002_agrega_la_tabla_bibliotecarios.py`: una sola tabla, bibliotecarios.

`crear_tablas.py` se borró: el esquema solo cambia con migraciones.

> Si una base ya tenía las tablas creadas a mano, se le avisa a Alembic sin tocar nada con
> `alembic stamp head`, y `alembic current` debe terminar en `(head)`.

## seguridad.py

Va en `backend/app/seguridad.py`. Se encarga de:

- `hashear` y `verificar_contrasena` con bcrypt.
- `crear_token` con JWT (python-jose). La clave y los minutos de vigencia salen del `.env`.
- `bibliotecario_actual`, el «gafete»: lo piden `POST`, `PUT` y `DELETE` de `/libros` y,
  sin un token válido, responde 401.

Lo usan `POST /login` en `api.py` y el modelo `Bibliotecario` en `modelos.py`.
