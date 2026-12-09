from logging.config import fileConfig

from alembic import context
from sqlalchemy import engine_from_config, pool

# 1. Base y la dirección de la base vienen de basedatos.py; importar modelos los registra.
from basedatos import Base, URL_BASE_DE_DATOS
import modelos  # noqa: F401

config = context.config
# 2. La dirección de la base, la que vive en basedatos.py (el % se duplica por configparser).
config.set_main_option("sqlalchemy.url", URL_BASE_DE_DATOS.replace("%", "%%"))

if config.config_file_name is not None:
    fileConfig(config.config_file_name, disable_existing_loggers=False)

# 3. El retrato de los modelos: Alembic compara esto contra la base para autogenerar.
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    context.configure(url=config.get_main_option("sqlalchemy.url"), target_metadata=target_metadata,
                      literal_binds=True, dialect_opts={"paramstyle": "named"})
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    conectable = engine_from_config(config.get_section(config.config_ini_section, {}), prefix="sqlalchemy.", poolclass=pool.NullPool)
    with conectable.connect() as conexion:
        context.configure(connection=conexion, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
