from datetime import date

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from basedatos import Base


class Socio(Base):
    __tablename__ = "socios"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100))
    credencial: Mapped[str] = mapped_column(String(20), unique=True)

    # Un socio tiene muchos préstamos; la FK vive en prestamos.
    prestamos: Mapped[list["Prestamo"]] = relationship(back_populates="socio", order_by="Prestamo.id")


class Prestamo(Base):
    __tablename__ = "prestamos"

    id: Mapped[int] = mapped_column(primary_key=True)
    socio_id: Mapped[int] = mapped_column(ForeignKey("socios.id"))
    titulo: Mapped[str] = mapped_column(String(200))
    fecha_salida: Mapped[date]
    # Vacía mientras el libro siga prestado: un préstamo activo todavía no tiene devolución.
    fecha_devolucion: Mapped[date | None]

    socio: Mapped["Socio"] = relationship(back_populates="prestamos")
