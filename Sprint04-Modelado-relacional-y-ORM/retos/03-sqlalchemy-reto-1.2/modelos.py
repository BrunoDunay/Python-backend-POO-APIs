from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from basedatos import Base


class Alumno(Base):
    __tablename__ = "alumnos"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(120), unique=True)

    def __repr__(self):
        return f"<Alumno {self.id}: {self.nombre}>"


# Debajo siguen Tarea y TareaUrgente exactamente como estaban: en este reto no se tocan.
class Tarea:
    def __init__(self, descripcion):
        self.descripcion = descripcion
        self.completada = False

    def completar(self):
        self.completada = True

    def mostrar(self):
        estado = "completada" if self.completada else "pendiente"
        return f"{self.descripcion} - {estado}"


class TareaUrgente(Tarea):
    def __init__(self, descripcion, fecha_limite):
        super().__init__(descripcion)
        self.fecha_limite = fecha_limite

    def mostrar(self):
        return f"¡URGENTE! {super().mostrar()} (vence el {self.fecha_limite})"
