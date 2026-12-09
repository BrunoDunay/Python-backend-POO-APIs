from basedatos import Sesion
from modelos import Alumno, Curso, Inscripcion

sesion = Sesion()

ximena = Alumno(nombre="Ximena Ruvalcaba", email="ximena@inadaptados.mx")
karla = Alumno(nombre="Karla Pedroza", email="karla@inadaptados.mx")
bruno = Alumno(nombre="Bruno Salas", email="bruno@inadaptados.mx")
sesion.add_all([ximena, karla, bruno])

python_basico = Curso(nombre="Python básico", profesor="Rodrigo Delgado")
bases_de_datos = Curso(nombre="Bases de datos", profesor="Ana Cardona")
sesion.add_all([python_basico, bases_de_datos])
sesion.commit()

sesion.add_all(
    [
        Inscripcion(alumno_id=ximena.id, curso_id=python_basico.id),
        Inscripcion(alumno_id=ximena.id, curso_id=bases_de_datos.id),
        Inscripcion(alumno_id=karla.id, curso_id=python_basico.id),
        Inscripcion(alumno_id=bruno.id, curso_id=bases_de_datos.id),
    ]
)
sesion.commit()

for alumno in sesion.query(Alumno).order_by(Alumno.id).all():
    print(f"{alumno.nombre} -> {[curso.nombre for curso in alumno.cursos]}")

for curso in sesion.query(Curso).order_by(Curso.id).all():
    print(f"{curso.nombre} -> {[alumno.nombre for alumno in curso.alumnos]}")

sesion.close()
