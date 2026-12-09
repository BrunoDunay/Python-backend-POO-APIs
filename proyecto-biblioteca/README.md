# Biblioteca Inadaptados · API

API REST de la biblioteca de Instituto Inadaptados, hecha en el curso de Programación Orientada
a Objetos. Lleva el catálogo de libros con sus autores y editoriales, los usuarios y sus préstamos.
Cualquiera puede consultar el catálogo; para dar de alta, editar o dar de baja libros hay que
iniciar sesión como bibliotecaria.

Hecha con FastAPI, SQLAlchemy 2, Alembic, PostgreSQL y pytest.

## Requisitos

- Python 3.14
- PostgreSQL (con el servicio encendido y la contraseña del usuario `postgres` a la mano)

## Instalación

1. Crea el entorno virtual en la raíz del proyecto:
   `python -m venv .venv`
2. Actívalo:
   Windows `.venv\Scripts\activate` · macOS y Linux `source .venv/bin/activate`
3. Instala las dependencias:
   `pip install -r backend/requirements.txt`
4. Copia `.env.example` como `.env` y cambia la contraseña de PostgreSQL y la `CLAVE_SECRETA`.
   (Si te lo saltas, `iniciar.py` lo copia por ti y te avisa.)

## Cómo correrlo

```
python iniciar.py
```

Crea la base si no existe, aplica las migraciones (`alembic upgrade head`), siembra los datos de
ejemplo si la base está vacía y levanta todo en http://127.0.0.1:8000:

- http://127.0.0.1:8000/ — el front: catálogo para el lector y panel para la bibliotecaria
- http://127.0.0.1:8000/docs — la documentación de la API

Se apaga con Ctrl+C.

Para empezar con una base limpia: `python iniciar.py --desde-cero` (pide confirmación antes de borrar).

## Cómo probarlo

```
cd backend
pytest
```

Las pruebas usan su propia base (`URL_BASE_DE_PRUEBAS`): la crean si no existe, le aplican las
migraciones y la siembran. No tocan la base de desarrollo.

## Variables del .env

| Variable | Para qué sirve | Ejemplo |
|---|---|---|
| `URL_BASE_DE_DATOS` | Base de desarrollo | `postgresql+psycopg://postgres:contraseña@localhost:5432/biblioteca` |
| `URL_BASE_DE_PRUEBAS` | Base que usa pytest; debe ser otra | `postgresql+psycopg://postgres:contraseña@localhost:5432/biblioteca_pruebas` |
| `CLAVE_SECRETA` | Firma de los tokens JWT; aleatoria y secreta | `python -c "import secrets; print(secrets.token_urlsafe(48))"` |
| `MINUTOS_VIGENCIA` | Minutos que dura un token | `30` |
| `CORREO_BIBLIOTECARIA` | Correo de la bibliotecaria que siembra la semilla | `ximena@inadaptados.mx` |
| `CONTRASENA_BIBLIOTECARIA` | Su contraseña (se guarda hasheada con bcrypt) | `contrasena-de-ximena` |

## El front

HTML, CSS y JavaScript sin build, sin Node y sin frameworks, en `backend/app/web/`. FastAPI lo
sirve con `StaticFiles`, montado después de todas las rutas de la API. Habla con la API con rutas
relativas y usa solo lo que dice el contrato: [docs/contrato-api.md](docs/contrato-api.md).

Para entrar al panel: `ximena@inadaptados.mx` con la contraseña de `CONTRASENA_BIBLIOTECARIA`.
