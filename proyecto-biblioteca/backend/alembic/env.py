from logging.config import fileConfig

from alembic import context
from sqlalchemy import create_engine, pool

from app import modelos  # noqa: F401  importarlo registra las tablas en Base.metadata
from app.basedatos import Base
from app.config import configuracion

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name, disable_existing_loggers=False)

target_metadata = Base.metadata

# Quien llama puede pasar otra URL (las pruebas usan su propia base);
# si no, se usa la de desarrollo del .env. Nunca se escribe en alembic.ini.
url_de_la_base = config.attributes.get("url_base_de_datos") or configuracion.url_base_de_datos


def run_migrations_offline() -> None:
    context.configure(
        url=url_de_la_base,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    motor = create_engine(url_de_la_base, poolclass=pool.NullPool)
    with motor.connect() as conexion:
        context.configure(connection=conexion, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
