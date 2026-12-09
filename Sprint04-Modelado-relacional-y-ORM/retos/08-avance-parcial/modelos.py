from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from basedatos import Base


class Alumno(Base):
    __tablename__ = "alumnos"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(120), unique=True)

    # Uno a muchos: un alumno tiene muchas tareas y cada tarea es de un solo alumno.
    # La clave foránea vive del lado de «muchos» (tareas.alumno_id): cada tarea guarda el
    # número de su dueño. En alumnos no cabría: una columna guarda un solo valor y un
    # alumno tiene varias tareas.
    tareas: Mapped[list["Tarea"]] = relationship(back_populates="alumno", order_by="Tarea.id")

    def __repr__(self):
        return f"<Alumno {self.id}: {self.nombre}>"


class Tarea(Base):
    __tablename__ = "tareas"

    id: Mapped[int] = mapped_column(primary_key=True)
    descripcion: Mapped[str] = mapped_column(String(200))
    completada: Mapped[bool] = mapped_column(default=False)
    # Herencia en una sola tabla: la columna tipo dice si la fila es una Tarea o una TareaUrgente.
    tipo: Mapped[str] = mapped_column(String(20))
    alumno_id: Mapped[int] = mapped_column(ForeignKey("alumnos.id"))

    # El otro extremo del uno a muchos: de una tarea se llega a su único dueño.
    alumno: Mapped["Alumno"] = relationship(back_populates="tareas")

    __mapper_args__ = {"polymorphic_on": "tipo", "polymorphic_identity": "normal"}

    def completar(self):
        self.completada = True

    def mostrar(self):
        estado = "completada" if self.completada else "pendiente"
        return f"{self.descripcion} - {estado}"

    def __repr__(self):
        return f"<Tarea {self.id}: {self.descripcion}>"


class TareaUrgente(Tarea):
    # Vive en la misma tabla tareas; para las tareas normales la columna queda vacía.
    fecha_limite: Mapped[str | None] = mapped_column(String(30), nullable=True)

    __mapper_args__ = {"polymorphic_identity": "urgente"}

    def mostrar(self):
        return f"¡URGENTE! {super().mostrar()} (vence el {self.fecha_limite})"
