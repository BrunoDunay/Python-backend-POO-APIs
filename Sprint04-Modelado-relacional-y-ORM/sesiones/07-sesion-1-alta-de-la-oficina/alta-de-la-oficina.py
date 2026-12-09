# alta-de-la-oficina.py — ejercicio guiado de la Sesión 1
# Antes de correrlo: python crear_tablas.py y python main.py (la oficina ya tiene a Ximena y a Karla).
#
# Datos del alta:
#   Regina Alvarado, regina@inadaptados.mx
#   Pendiente normal:  "Actualizar el padrón de inscripciones"
#   Pendiente urgente: "Entregar el corte de caja", vence el "martes"

from basedatos import Sesion
from gestor import GestorDeTareas
from modelos import Alumno

sesion = Sesion()

# 1. Alta de Regina, guardada, y el objeto tal cual.
regina = Alumno(nombre="Regina Alvarado", email="regina@inadaptados.mx")
sesion.add(regina)
sesion.commit()
print("1. Alta:", regina)

# 2. Sus dos pendientes con el gestor de siempre, y cuántos tiene la oficina.
gestor = GestorDeTareas(sesion)
gestor.agregar_tarea("Actualizar el padrón de inscripciones", regina)
gestor.agregar_urgente("Entregar el corte de caja", "martes", regina)
print("2. Pendientes de la oficina:", gestor.total_pendientes())

# 3. Los pendientes de Regina navegando desde ella, y de cada uno, su dueño navegando de vuelta.
print("3. Lo que le toca a", regina.nombre + ":")
for tarea in regina.tareas:
    print("   -", tarea.mostrar(), "| dueño:", tarea.alumno.nombre)

# 4. Sesión nueva: buscarla por nombre y contar sus pendientes.
sesion.close()
otra_sesion = Sesion()
encontrada = otra_sesion.query(Alumno).filter_by(nombre="Regina Alvarado").first()
print("4. Después de cerrar la sesión:", encontrada, "con", len(encontrada.tareas), "pendientes")
otra_sesion.close()
