# sesion-1.4.py — las cinco operaciones, en este orden.
# Antes de correrlo: python crear_tablas.py (deja las tablas vacías).

from basedatos import Sesion
from modelos import Alumno

sesion = Sesion()

# Operación 1 — tres alumnos en un solo add_all y un solo commit.
sesion.add_all(
    [
        Alumno(nombre="Ximena Ruvalcaba", email="ximena@inadaptados.mx"),
        Alumno(nombre="Karla Pedroza", email="karla@inadaptados.mx"),
        Alumno(nombre="Bruno Salas", email="bruno@inadaptados.mx"),
    ]
)
sesion.commit()

# Operación 2 — todos los alumnos, ordenados por id.
print("1. Todos los alumnos:")
for alumno in sesion.query(Alumno).order_by(Alumno.id).all():
    print("  ", alumno.id, alumno.nombre, alumno.email)

# Operación 3 — busca a Karla Pedroza por su nombre: filter_by cerrado con first.
buscada = sesion.query(Alumno).filter_by(nombre="Karla Pedroza").first()
print("2. Buscada por nombre:", buscada)

# Operación 4 — cuántos alumnos hay en total, con count.
total = sesion.query(Alumno).count()
print("3. Total de alumnos:", total)

# Operación 5 — cierra la sesión, abre una nueva y vuelve a preguntar.
sesion.close()

otra_sesion = Sesion()
guardados = otra_sesion.query(Alumno).order_by(Alumno.nombre).all()
print("4. Desde una sesión nueva:", len(guardados), "alumnos")
for alumno in guardados:
    print("  ", alumno.nombre)
otra_sesion.close()
