from datetime import date

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from basedatos import Base


class Libro(Base):
    __tablename__ = "libros"

    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(200))
    autor: Mapped[str] = mapped_column(String(100))

    prestamos: Mapped[list["Prestamo"]] = relationship(back_populates="libro", order_by="Prestamo.id")


class Persona(Base):
    __tablename__ = "personas"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100))

    prestamos: Mapped[list["Prestamo"]] = relationship(back_populates="persona", order_by="Prestamo.id")


class Prestamo(Base):
    """El préstamo es un registro propio, no un estado del libro: así queda la historia completa."""

    __tablename__ = "prestamos"

    id: Mapped[int] = mapped_column(primary_key=True)
    libro_id: Mapped[int] = mapped_column(ForeignKey("libros.id"))
    persona_id: Mapped[int] = mapped_column(ForeignKey("personas.id"))
    fecha_salida: Mapped[date] = mapped_column(default=date.today)
    fecha_devolucion: Mapped[date | None]  # vacía = el libro sigue prestado

    libro: Mapped["Libro"] = relationship(back_populates="prestamos")
    persona: Mapped["Persona"] = relationship(back_populates="prestamos")
