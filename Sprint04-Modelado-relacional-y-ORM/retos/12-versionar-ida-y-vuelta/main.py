from basedatos import Sesion
from gestor import GestorDeTareas, TareaNoEncontradaError
from modelos import Alumno, Curso, Inscripcion

sesion = Sesion()

ximena = Alumno(nombre="Ximena Ruvalcaba", email="ximena@inadaptados.mx")
karla = Alumno(nombre="Karla Pedroza", email="karla@inadaptados.mx")
emiliano = Alumno(nombre="Emiliano Rangel", email="emiliano@inadaptados.mx")
sesion.add_all([ximena, karla, emiliano])
sesion.commit()
print("Alta:", ximena, karla, emiliano)

gestor = GestorDeTareas(sesion)
gestor.agregar_tarea("Entregar el corte de caja", ximena)
gestor.agregar_tarea("Llamar a los proveedores de papelería", karla)
gestor.agregar_urgente("Depositar la nómina", "jueves", ximena)
gestor.marcar_completada(1)
print("Tareas de la oficina:")
gestor.listar_tareas()
print("Pendientes:", gestor.total_pendientes())

print(f"De {ximena.nombre} a sus tareas:")
for tarea in ximena.tareas:
    print("  -", tarea.mostrar(), "| dueño:", tarea.alumno.nombre)

try:
    gestor.marcar_completada(99)
except TareaNoEncontradaError as error:
    print("Aviso:", error)

python_basico = Curso(nombre="Python básico", profesor="Rodrigo Delgado")
bases_de_datos = Curso(nombre="Bases de datos", profesor="Ana Cardona")
sesion.add_all([python_basico, bases_de_datos])
sesion.commit()

sesion.add_all(
    [
        Inscripcion(alumno_id=karla.id, curso_id=python_basico.id),
        Inscripcion(alumno_id=emiliano.id, curso_id=python_basico.id),
        Inscripcion(alumno_id=emiliano.id, curso_id=bases_de_datos.id),
    ]
)
sesion.commit()

print("Cursos de cada alumno:")
for alumno in sesion.query(Alumno).order_by(Alumno.id).all():
    print(f"  {alumno.nombre} -> {[curso.nombre for curso in alumno.cursos]}")
print("Alumnos de cada curso:")
for curso in sesion.query(Curso).order_by(Curso.id).all():
    print(f"  {curso.nombre} -> {[alumno.nombre for alumno in curso.alumnos]}")

sesion.close()
