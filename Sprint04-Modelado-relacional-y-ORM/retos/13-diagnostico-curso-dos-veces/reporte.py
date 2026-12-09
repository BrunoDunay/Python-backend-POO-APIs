# REPORTE DE INSCRIPCIONES — coordinación académica
# (no corrijas nada todavía: primero observa)

from basedatos import Sesion
from modelos import Alumno, Curso

sesion = Sesion()

print("CURSOS POR ALUMNO")
for alumno in sesion.query(Alumno).order_by(Alumno.id).all():
    cursos = [inscripcion.curso.nombre for inscripcion in alumno.inscripciones]
    print(f"  {alumno.nombre}: {cursos}")

print()
print("INSCRITOS POR CURSO")
for curso in sesion.query(Curso).order_by(Curso.id).all():
    print(f"  {curso.nombre}: {len(curso.inscripciones)} inscritos")

sesion.close()
