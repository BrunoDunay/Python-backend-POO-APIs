from basedatos import Sesion
from gestor import GestorDeTareas, TareaNoEncontradaError
from modelos import Alumno

sesion = Sesion()

ximena = Alumno(nombre="Ximena Ruvalcaba", email="ximena@inadaptados.mx")
karla = Alumno(nombre="Karla Pedroza", email="karla@inadaptados.mx")
sesion.add_all([ximena, karla])
sesion.commit()
print("Alta:", ximena, karla)

gestor = GestorDeTareas(sesion)
gestor.agregar_tarea("Entregar el corte de caja", ximena)
gestor.agregar_tarea("Llamar a los proveedores de papelería", karla)
gestor.agregar_urgente("Depositar la nómina", "jueves", ximena)
gestor.marcar_completada(1)

print("Tareas de la oficina:")
gestor.listar_tareas()
print("Pendientes:", gestor.total_pendientes())

# Navegar la relación en los dos sentidos
print(f"De {ximena.nombre} a sus tareas:")
for tarea in ximena.tareas:
    print("  -", tarea.mostrar())
print("De cada tarea a su dueño:")
for tarea in karla.tareas + ximena.tareas:
    print("  -", tarea.descripcion, "| dueño:", tarea.alumno.nombre)

try:
    gestor.marcar_completada(99)
except TareaNoEncontradaError as error:
    print("Aviso:", error)

sesion.close()
