# Contrato de la API · Biblioteca Inadaptados

Base: `http://127.0.0.1:8000` · JSON en UTF-8 · Errores siempre como `{"detail": ...}`.
**Token:** se obtiene en `POST /login` y se manda como `Authorization: Bearer <access_token>`. Dura `MINUTOS_VIGENCIA` (30 por omisión).

| Método | Ruta | Token | Recibe | Éxito |
|---|---|---|---|---|
| GET | `/salud` | no | — | 200 |
| POST | `/login` | no | formulario `username` (correo), `password` | 200 `Token` |
| GET | `/autores` | no | — | 200 `[Autor]` ordenados por id |
| GET | `/editoriales` | no | — | 200 `[Editorial]` ordenadas por id |
| GET | `/libros` | no | query `skip` (≥0, def. 0), `limit` (1–100, def. 10), `autor_id`, `editorial_id` | 200 `[Libro]` ordenados por id; filtra y después recorta |
| GET | `/libros/{libro_id}` | no | — | 200 `Libro` |
| POST | `/libros` | **sí** | JSON `{nombre, autor_id, editorial_id}` | 201 `Libro` |
| PUT | `/libros/{libro_id}` | **sí** | JSON con cualquiera de `nombre`, `autor_id`, `editorial_id` | 200 `Libro` |
| DELETE | `/libros/{libro_id}` | **sí** | — | 204 sin cuerpo |

`nombre`: texto de 1 a 200 caracteres, sin poder ir vacío ni solo con espacios.
La API **no** devuelve el total de libros: si llegan menos de `limit`, ya no hay más páginas.

## Ejemplos reales

```
GET /salud            → {"estado": "ok", "servicio": "Biblioteca Inadaptados"}
POST /login           → {"access_token": "eyJhbGciOiJIUzI1NiIs...", "token_type": "bearer"}
GET /autores          → [{"id": 1, "nombre": "Juan Rulfo"}, {"id": 2, "nombre": "Elena Garro"}]
GET /editoriales      → [{"id": 1, "nombre": "Fondo de Cultura Económica"}, {"id": 2, "nombre": "Joaquín Mortiz"}]
GET /libros?limit=2   → [{"id": 1, "nombre": "Pedro Páramo", "autor_id": 1, "editorial_id": 1},
                         {"id": 2, "nombre": "El llano en llamas", "autor_id": 1, "editorial_id": 1}]
GET /libros?skip=50   → []
GET /libros/1         → {"id": 1, "nombre": "Pedro Páramo", "autor_id": 1, "editorial_id": 1}
POST /libros  {"nombre": "Balún Canán", "autor_id": 2, "editorial_id": 2}
              → 201 {"id": 4, "nombre": "Balún Canán", "autor_id": 2, "editorial_id": 2}
PUT /libros/4 {"nombre": "Balún Canán (2a ed.)"}
              → 200 {"id": 4, "nombre": "Balún Canán (2a ed.)", "autor_id": 2, "editorial_id": 2}
DELETE /libros/4 → 204
```

## Errores (mensajes exactos)

| Código | Cuándo | Rutas | `detail` |
|---|---|---|---|
| 400 | `autor_id` no existe | POST, PUT `/libros` | `"No existe un autor con id 99"` |
| 400 | `editorial_id` no existe | POST, PUT `/libros` | `"No existe una editorial con id 99"` |
| 401 | correo o contraseña mal | POST `/login` | `"Correo o contraseña incorrectos."` |
| 401 | sin token | POST, PUT, DELETE `/libros` | `"Falta el token: inicia sesión."` |
| 401 | token alterado o vencido | POST, PUT, DELETE `/libros` | `"Token inválido o vencido."` |
| 404 | el libro no existe | GET, PUT, DELETE `/libros/{id}` | `"No existe un libro con id 999999"` |
| 409 | el libro tiene préstamos | DELETE `/libros/{id}` | `"No se puede dar de baja «Pedro Páramo» porque tiene 2 préstamo(s) registrados."` |
| 422 | datos inválidos | POST, PUT `/libros`, GET `/libros` | lista de errores de Pydantic (abajo) |

Forma del 422 (`loc` dice qué campo falló; `msg` viene de Pydantic, en inglés salvo los mensajes propios):

```json
{"detail": [{"type": "value_error", "loc": ["body", "nombre"],
  "msg": "Value error, El nombre del libro no puede estar vacío", "input": " ", "ctx": {"error": {}}}]}
{"detail": [{"type": "greater_than_equal", "loc": ["query", "limit"],
  "msg": "Input should be greater than or equal to 1", "input": "0", "ctx": {"ge": 1}}]}
```
