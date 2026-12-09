import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Base propia: biblioteca_barrio. La contraseña sale de PGPASSWORD.
CONTRASENA = os.environ.get("PGPASSWORD", "TU_CONTRASEÑA")
URL_BASE_DE_DATOS = f"postgresql+psycopg://postgres:{CONTRASENA}@localhost:5432/biblioteca_barrio"

motor = create_engine(URL_BASE_DE_DATOS)
Sesion = sessionmaker(bind=motor)


class Base(DeclarativeBase):
    pass


def obtener_sesion():
    sesion = Sesion()
    try:
        yield sesion
    finally:
        sesion.close()
