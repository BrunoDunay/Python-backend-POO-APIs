from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from basedatos import Base

class Tarea(Base):

    __tablename__ = "tareas"

    id: Mapped[int] = mapped_column(primary_key=True)
    descripcion: Mapped[str] = mapped_column(String(250))
    completada: Mapped[bool] = mapped_column(default=False)
    responsable_id: Mapped[int | None] = mapped_column(ForeignKey("responsables.id"))

    responsable: Mapped["Responsable | None"] = relationship()

    def __init__(self, descripcion):
        self.descripcion = descripcion
        self.completada = False
        self.responsable = None

    def completar(self):
        self.completada = True

    def asignar(self, responsable):
        self.responsable = responsable

    def mostrar(self):
        estado = "completada" if self.completada else "pendiente"
        asignado = ""

        if self.responsable is not None:
            asignado = self.responsable.contacto()
        else:
            asignado = "N/A"
        return f"{self.descripcion} - {estado} - {asignado}"
