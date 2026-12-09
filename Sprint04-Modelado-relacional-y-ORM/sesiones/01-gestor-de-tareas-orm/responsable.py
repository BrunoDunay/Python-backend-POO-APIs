from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from basedatos import Base

class Responsable(Base):

    __tablename__ = "responsables"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100))
    correo: Mapped[str] = mapped_column(String(100))

    def __init__(self, nombre, correo):
        self.nombre = nombre
        self.correo = correo

    def contacto(self):
        return f"{self.nombre} <{self.correo}>"
