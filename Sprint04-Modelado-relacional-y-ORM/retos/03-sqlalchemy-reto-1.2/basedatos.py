import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# La cadena de conexión vive aquí y en ningún otro archivo, con el driver escrito.
# La contraseña se lee de la variable de entorno PGPASSWORD para no subirla a git:
#   Windows (PowerShell):  $env:PGPASSWORD = "tu-contraseña"
#   macOS / Linux:         export PGPASSWORD="tu-contraseña"
CONTRASENA = os.environ.get("PGPASSWORD", "TU_CONTRASEÑA")
URL_BASE_DE_DATOS = f"postgresql+psycopg://postgres:{CONTRASENA}@localhost:5432/inadaptados_sprint4"

motor = create_engine(URL_BASE_DE_DATOS)
Sesion = sessionmaker(bind=motor)


class Base(DeclarativeBase):
    pass
