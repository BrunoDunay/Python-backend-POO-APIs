"""Siembra los datos de ejemplo de la biblioteca.

Se puede correr las veces que sea: si ya hay libros no los vuelve a sembrar,
y a la bibliotecaria solo la agrega si todavía no existe.

Uso (desde backend/):  python semilla.py
"""

from datetime import date, timedelta

from sqlalchemy.orm import Session

from app.config import configuracion
from app.modelos import Autor, Bibliotecario, Editorial, Libro, Prestamo, Usuario
from app.seguridad import hashear


def sembrar_catalogo(sesion: Session) -> bool:
    """Siembra autores, editoriales, libros, usuarios y préstamos. Devuelve True si sembró."""
    if sesion.query(Libro).count() > 0:
        return False

    rulfo = Autor(nombre="Juan Rulfo")
    garro = Autor(nombre="Elena Garro")
    fce = Editorial(nombre="Fondo de Cultura Económica")
    mortiz = Editorial(nombre="Joaquín Mortiz")

    sesion.add_all([rulfo, garro, fce, mortiz])
    sesion.flush()

    # Uno por uno, para que los ids queden 1, 2 y 3 en este orden.
    libros = []
    for nombre, autor, editorial in (
        ("Pedro Páramo", rulfo, fce),
        ("El llano en llamas", rulfo, fce),
        ("Los recuerdos del porvenir", garro, mortiz),
    ):
        libro = Libro(nombre=nombre, autor=autor, editorial=editorial)
        sesion.add(libro)
        sesion.flush()
        libros.append(libro)
    pedro_paramo, _llano, recuerdos = libros

    karla = Usuario(nombre="Karla Pedroza", edad=22, direccion="Calle Nieto 305")
    beto = Usuario(nombre="Beto Rangel", edad=19, direccion="Av. Madero 120")

    entrega = date.today() + timedelta(days=14)
    sesion.add_all(
        [
            karla, beto,
            Prestamo(usuario=karla, libro=pedro_paramo, fecha_entrega=entrega),
            Prestamo(usuario=karla, libro=recuerdos, fecha_entrega=entrega),
            Prestamo(usuario=beto, libro=pedro_paramo, fecha_entrega=entrega),
        ]
    )
    sesion.commit()
    return True


def sembrar_bibliotecaria(sesion: Session) -> bool:
    """Agrega a Ximena con su contraseña hasheada. Devuelve True si la agregó."""
    correo = configuracion.correo_bibliotecaria
    if sesion.query(Bibliotecario).filter_by(correo=correo).first() is not None:
        return False
    sesion.add(
        Bibliotecario(
            nombre="Ximena Ruvalcaba",
            turno="matutino",
            correo=correo,
            contrasena_hash=hashear(configuracion.contrasena_bibliotecaria),
        )
    )
    sesion.commit()
    return True


def sembrar(sesion: Session) -> None:
    if sembrar_catalogo(sesion):
        print("Catálogo sembrado:", sesion.query(Libro).count(), "libros.")
    else:
        print("El catálogo ya tenía libros; no se volvió a sembrar.")
    if sembrar_bibliotecaria(sesion):
        print("Bibliotecaria agregada:", configuracion.correo_bibliotecaria)
    else:
        print("La bibliotecaria ya existía.")


if __name__ == "__main__":
    from app.basedatos import Sesion

    with Sesion() as sesion:
        sembrar(sesion)
