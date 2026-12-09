from basedatos import Sesion
from excepciones import InscripcionRepetidaError, TareaNoEncontradaError
from gestor import GestorDeTareas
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

gestor.inscribir(karla, python_basico)
gestor.inscribir(emiliano, python_basico)
gestor.inscribir(emiliano, bases_de_datos)
try:
    gestor.inscribir(karla, python_basico)
except InscripcionRepetidaError as error:
    print("Aviso:", error)

print("Cursos de cada alumno:")
for alumno in sesion.query(Alumno).order_by(Alumno.id).all():
    print(f"  {alumno.nombre} -> {[curso.nombre for curso in alumno.cursos]}")
print("Alumnos de cada curso:")
for curso in sesion.query(Curso).order_by(Curso.id).all():
    print(f"  {curso.nombre} -> {[alumno.nombre for alumno in curso.alumnos]}")
for inscripcion in sesion.query(Inscripcion).order_by(Inscripcion.id).all():
    print(f"  {inscripcion.alumno.nombre} se inscribió a {inscripcion.curso.nombre} el {inscripcion.fecha_inscripcion}")

sesion.close()
