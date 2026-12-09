# CLAUDE.md

Este archivo orienta a Claude Code cuando trabaja en este repositorio.

## Qué es

API REST de la biblioteca de Instituto Inadaptados: catálogo de libros con autores, editoriales,
usuarios y préstamos. Las lecturas son abiertas; las escrituras sobre `/libros` piden el token
JWT de una bibliotecaria.

## Estructura

```
proyecto-biblioteca/
├── iniciar.py            prepara la base (crea, migra, siembra) y levanta la API
├── .env / .env.example   configuración y secretos (el .env no se sube)
├── docs/contrato-api.md  contrato de la API para el front
└── backend/
    ├── app/
    │   ├── api.py          rutas de FastAPI
    │   ├── basedatos.py    motor, Sesion, Base, obtener_sesion, crear/borrar base
    │   ├── config.py       Configuracion (pydantic-settings) leída del .env
    │   ├── modelos.py      modelos de SQLAlchemy 2
    │   ├── esquemas.py     esquemas de Pydantic (entrada y salida)
    │   ├── seguridad.py    bcrypt, JWT y el gafete bibliotecario_actual
    │   ├── catalogo.py     lógica del catálogo
    │   ├── migraciones.py  alembic upgrade/downgrade desde Python
    │   ├── excepciones.py
    │   └── web/            el front: index.html, app.js y estilos.css (sin build)
    ├── alembic/ y alembic.ini
    ├── semilla.py          datos de ejemplo; se puede correr dos veces sin tronar
    ├── tests/              conftest.py y test_api.py
    ├── pytest.ini
    └── requirements.txt
```

## Comandos

Todos desde `backend/` con el `.venv` activado, salvo `iniciar.py`, que se corre desde la raíz.

- Levantar todo: `python iniciar.py` (o `python iniciar.py --desde-cero`)
- Pruebas: `pytest`
- Migraciones: `alembic upgrade head`, `alembic revision --autogenerate -m "..."`, `alembic current`
- Sembrar a mano: `python semilla.py`

## Reglas del proyecto

- Proyecto escolar del curso de POO de Instituto Inadaptados: la API de una biblioteca con FastAPI,
  SQLAlchemy 2, Alembic, PostgreSQL y pytest. Python 3.14 en Windows.
- Todo el código, los nombres y los mensajes van en español y en snake_case. Excepción: los nombres
  que obliga un estándar (access_token, token_type, username, password).
- El esquema de la base solo cambia con migraciones de Alembic. Nunca Base.metadata.create_all.
- Ningún secreto en el código: la URL de la base, la clave del JWT y la contraseña de la
  bibliotecaria viven en .env, y .env nunca se sube a git.
- No hay Node ni npm en este proyecto. El front es HTML, CSS y JavaScript sin build, servido por
  FastAPI.
- Antes de dar algo por terminado, corre pytest y enséñame el resultado. Si una prueba falla, no la
  borres ni la debilites: arregla el código o pregúntame.
- Al terminar cada tarea, dime qué archivos tocaste y por qué, en máximo cinco viñetas.
