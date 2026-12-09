# taller_modelos.py — Taller El Rayo: el motor, las sesiones, Base y los modelos.
# Todo vive en su propia base, taller (createdb -U postgres taller), nunca en inadaptados.
import os

from sqlalchemy import ForeignKey, String, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, sessionmaker

# La cadena de conexión, una sola vez y con el driver. La contraseña sale de PGPASSWORD.
CONTRASENA = os.environ.get("PGPASSWORD", "TU_CONTRASEÑA")
URL_BASE_DE_DATOS = f"postgresql+psycopg://postgres:{CONTRASENA}@localhost:5432/taller"

motor = create_engine(URL_BASE_DE_DATOS)
Sesion = sessionmaker(bind=motor)


class Base(DeclarativeBase):
    pass


class Cliente(Base):
    __tablename__ = "clientes"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100))
    # El mecánico no quiere dos clientes con el mismo teléfono.
    telefono: Mapped[str] = mapped_column(String(20), unique=True)

    # Uno a muchos: un cliente deja varias bicicletas.
    bicicletas: Mapped[list["Bicicleta"]] = relationship(back_populates="cliente", order_by="Bicicleta.id")

    def __repr__(self):
        return f"<Cliente {self.id}: {self.nombre}>"


class Bicicleta(Base):
    __tablename__ = "bicicletas"

    id: Mapped[int] = mapped_column(primary_key=True)
    descripcion: Mapped[str] = mapped_column(String(100))
    # La FK vive del lado de «muchos»: cada bicicleta es de un solo cliente.
    cliente_id: Mapped[int] = mapped_column(ForeignKey("clientes.id"))

    cliente: Mapped["Cliente"] = relationship(back_populates="bicicletas")
    # Uno a muchos: una bicicleta acumula reparaciones, una por visita.
    reparaciones: Mapped[list["Reparacion"]] = relationship(back_populates="bicicleta", order_by="Reparacion.id")

    def __repr__(self):
        return f"<Bicicleta {self.id}: {self.descripcion}>"


class Reparacion(Base):
    __tablename__ = "reparaciones"

    id: Mapped[int] = mapped_column(primary_key=True)
    trabajo: Mapped[str] = mapped_column(String(200))
    cobro: Mapped[int]  # en pesos
    # «Si ya se entregó» arranca en falso: toda reparación nueva sigue en el taller.
    entregada: Mapped[bool] = mapped_column(default=False)
    bicicleta_id: Mapped[int] = mapped_column(ForeignKey("bicicletas.id"))

    bicicleta: Mapped["Bicicleta"] = relationship(back_populates="reparaciones")

    def __repr__(self):
        return f"<Reparacion {self.id}: {self.trabajo}>"


if __name__ == "__main__":
    # Crea las tablas en el PostgreSQL local (borra lo que hubiera: es un script de desarrollo).
    Base.metadata.drop_all(motor)
    Base.metadata.create_all(motor)
    print("Tablas creadas:", sorted(Base.metadata.tables))
