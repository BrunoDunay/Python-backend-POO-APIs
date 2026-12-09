import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# La cadena de conexión vive aquí y en ningún otro archivo. La contraseña sale de PGPASSWORD.
CONTRASENA = os.environ.get("PGPASSWORD", "TU_CONTRASEÑA")
URL_BASE_DE_DATOS = f"postgresql+psycopg://postgres:{CONTRASENA}@localhost:5432/inadaptados_sprint5"

motor = create_engine(URL_BASE_DE_DATOS)
Sesion = sessionmaker(bind=motor)


class Base(DeclarativeBase):
    pass


def obtener_sesion():
    """Abre una sesión para una petición, la entrega con yield y siempre la cierra."""
    sesion = Sesion()
    try:
        yield sesion
    finally:
        sesion.close()
