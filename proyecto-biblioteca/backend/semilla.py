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

# Libros que vienen del catálogo del front de Angular (Rincón Sabio). Ese catálogo no
# guarda la editorial, y la editorial depende de la edición que tenga la biblioteca,
# así que entran con «Sin editorial registrada» para corregirla desde el panel.
# Cada uno trae su portada, servida por el front desde app/web/img/portadas/.
EDITORIAL_SIN_REGISTRAR = "Sin editorial registrada"
LIBROS_DE_RINCON_SABIO = [
    ("Romper el Círculo", "Colleen Hoover", "/img/portadas/romper-el-circulo.jpg"),
    ("Ugly Love", "Colleen Hoover", "/img/portadas/ugly-love.jpg"),
    ("Volver a empezar", "Colleen Hoover", "/img/portadas/volver-a-empezar.jpg"),
    ("Nosotros en la Luna", "Alice Kellen", "/img/portadas/nosotros-en-la-luna.jpg"),
    ("Cómo hacer que te pasen cosas buenas", "Marian Rojas Estapé", "/img/portadas/como-hacer-que-te-pasen-cosas-buenas.jpeg"),
    ("Cuentos completos", "Julio Cortázar", "/img/portadas/cuentos-completos.jpg"),
    ("El mapa de los anhelos", "Alice Kellen", "/img/portadas/el-mapa-de-los-anhelos.jpg"),
    ("La encrucijada", "Alejandra Díaz", "/img/portadas/la-encrucijada.jpg"),
    ("Hijos de la fábula", "Fernando Aramburu", "/img/portadas/hijos-de-la-fabula.jpg"),
    ("La bibliotecaria de Auschwitz", "Antonio Iturbe", "/img/portadas/la-bibliotecaria-de-auschwitz.jpg"),
    ("Tu sueño imperios han sido", "Álvaro Enrigue", "/img/portadas/tu-sueno-imperios-han-sido.jpeg"),
    ("La última casa", "Arantxa Urretabizkaia", "/img/portadas/la-ultima-casa.jpg"),
    ("Los siguientes", "Pedro Simón", "/img/portadas/los-siguientes.jpg"),
    ("Silencios que matan", "Jordan Harper", "/img/portadas/silencios-que-matan.jpeg"),
    ("Cordillera", "Marta del Riego Anta", "/img/portadas/cordillera.jpeg"),
    ("La noche en que todo cambió", "Dolores Redondo", "/img/portadas/la-noche-en-que-todo-cambio.webp"),
    ("Cuarenta y tres maneras de soltarse el pelo", "Elvira Sastre", "/img/portadas/cuarenta-y-tres-maneras-de-soltarse-el-pelo.jpg"),
    ("Los señores del tiempo", "Eva García Sáenz de Urturi", "/img/portadas/los-senores-del-tiempo.webp"),
    ("La casa de los espíritus", "Isabel Allende", "/img/portadas/la-casa-de-los-espiritus.webp"),
    ("Rayuela", "Julio Cortázar", "/img/portadas/rayuela.jpg"),
    ("De animales a dioses", "Yuval Noah Harari", "/img/portadas/de-animales-a-dioses.jpg"),
    ("1984", "George Orwell", "/img/portadas/1984.jpg"),
    ("Hábitos Atómicos", "James Clear", "/img/portadas/habitos-atomicos.jpg"),
    ("El nombre del viento", "Patrick Rothfuss", "/img/portadas/el-nombre-del-viento.jpg"),
    ("El Alquimista", "Paulo Coelho", "/img/portadas/el-alquimista.jpg"),
    ("El hombre en busca de sentido", "Viktor Frankl", "/img/portadas/el-hombre-en-busca-de-sentido.jpg"),
    ("Crónica de una muerte anunciada", "Gabriel García Márquez", "/img/portadas/cronica-de-una-muerte-anunciada.jpg"),
    ("Los hombres me explican cosas", "Rebecca Solnit", "/img/portadas/los-hombres-me-explican-cosas.jpg"),
    ("Un mundo feliz", "Aldous Huxley", "/img/portadas/un-mundo-feliz.jpg"),
]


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

    sin_editorial = Editorial(nombre=EDITORIAL_SIN_REGISTRAR)
    sesion.add(sin_editorial)
    autores = {}
    for nombre, nombre_autor, portada in LIBROS_DE_RINCON_SABIO:
        if nombre_autor not in autores:
            autores[nombre_autor] = Autor(nombre=nombre_autor)
            sesion.add(autores[nombre_autor])
        sesion.add(Libro(nombre=nombre, autor=autores[nombre_autor], editorial=sin_editorial, portada=portada))
        sesion.flush()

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
