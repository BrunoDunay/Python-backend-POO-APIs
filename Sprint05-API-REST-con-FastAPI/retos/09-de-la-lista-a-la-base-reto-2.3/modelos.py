from datetime import date

from sqlalchemy import ForeignKey, String, UniqueConstraint, func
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
    inscripciones: Mapped[list["Inscripcion"]] = relationship(back_populates="alumno", order_by="Inscripcion.id")
    # Atajo de solo lectura: los cursos del alumno, pasando por la tabla intermedia inscripciones.
    cursos: Mapped[list["Curso"]] = relationship(
        secondary="inscripciones", back_populates="alumnos", viewonly=True, order_by="Curso.id"
    )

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


class Curso(Base):
    __tablename__ = "cursos"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100), unique=True)
    profesor: Mapped[str] = mapped_column(String(100))

    # Muchos a muchos con Alumno: ninguno de los dos «es dueño» del otro, así que la relación
    # vive en una tercera tabla (inscripciones) con una clave foránea hacia cada lado.
    inscripciones: Mapped[list["Inscripcion"]] = relationship(back_populates="curso", order_by="Inscripcion.id")
    # Atajo de solo lectura (viewonly): se escribe creando Inscripcion, no tocando esta lista.
    alumnos: Mapped[list["Alumno"]] = relationship(
        secondary="inscripciones", back_populates="cursos", viewonly=True, order_by="Alumno.id"
    )

    def __repr__(self):
        return f"<Curso {self.id}: {self.nombre}>"


class Inscripcion(Base):
    __tablename__ = "inscripciones"
    # La misma persona no se puede inscribir dos veces en el mismo curso: lo cuida la base.
    __table_args__ = (UniqueConstraint("alumno_id", "curso_id", name="uq_inscripciones_alumno_curso"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    alumno_id: Mapped[int] = mapped_column(ForeignKey("alumnos.id"))
    curso_id: Mapped[int] = mapped_column(ForeignKey("cursos.id"))
    # Se llena sola con la fecha del día: default para Python y server_default para la base
    # (así la migración también puede llenar las filas que ya existían).
    fecha_inscripcion: Mapped[date] = mapped_column(default=date.today, server_default=func.current_date())

    # Los dos lados de la tabla intermedia: de una inscripción a su alumno y a su curso.
    alumno: Mapped["Alumno"] = relationship(back_populates="inscripciones")
    curso: Mapped["Curso"] = relationship(back_populates="inscripciones")

    def __repr__(self):
        return f"<Inscripcion alumno={self.alumno_id} curso={self.curso_id}>"
