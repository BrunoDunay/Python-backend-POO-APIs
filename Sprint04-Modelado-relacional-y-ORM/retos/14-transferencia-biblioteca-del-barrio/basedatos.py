import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Base propia y vacía: biblioteca del barrio (aquí se llama la_sombrilla para no chocar con
# otra base biblioteca que ya existe en esta computadora). La contraseña sale de PGPASSWORD.
CONTRASENA = os.environ.get("PGPASSWORD", "TU_CONTRASEÑA")
URL_BASE_DE_DATOS = f"postgresql+psycopg://postgres:{CONTRASENA}@localhost:5432/la_sombrilla"

motor = create_engine(URL_BASE_DE_DATOS)
Sesion = sessionmaker(bind=motor)


class Base(DeclarativeBase):
    pass
