from sqlalchemy import create_engine, text
from sqlalchemy.engine import make_url
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.config import configuracion

motor = create_engine(configuracion.url_base_de_datos)
Sesion = sessionmaker(bind=motor)


class Base(DeclarativeBase):
    pass


def obtener_sesion():
    sesion = Sesion()
    try:
        yield sesion
    finally:
        sesion.close()


def _motor_de_administracion(url: str):
    """Motor conectado a la base 'postgres', para crear o borrar otras bases."""
    return create_engine(
        make_url(url).set(database="postgres"), isolation_level="AUTOCOMMIT"
    )


def crear_base_si_no_existe(url: str = configuracion.url_base_de_datos) -> bool:
    """Crea la base de la URL si no existe. Devuelve True si la creó."""
    nombre = make_url(url).database
    motor_admin = _motor_de_administracion(url)
    try:
        with motor_admin.connect() as conexion:
            existe = conexion.execute(
                text("SELECT 1 FROM pg_database WHERE datname = :nombre"),
                {"nombre": nombre},
            ).scalar()
            if not existe:
                conexion.execute(text(f'CREATE DATABASE "{nombre}"'))
                return True
            return False
    finally:
        motor_admin.dispose()


def borrar_base(url: str = configuracion.url_base_de_datos) -> None:
    """Borra la base de la URL, cerrando antes las conexiones que tenga abiertas."""
    nombre = make_url(url).database
    motor.dispose()
    motor_admin = _motor_de_administracion(url)
    try:
        with motor_admin.connect() as conexion:
            conexion.execute(text(f'DROP DATABASE IF EXISTS "{nombre}" WITH (FORCE)'))
    finally:
        motor_admin.dispose()
