# poblar_diagnostico.py — los datos del diagnóstico.
# RECONSTRUIDO: el curso no incluyó el archivo. Reproduce lo que describe el enunciado:
# 5 alumnos, 3 cursos y la hoja de la coordinación, más la inscripción que se capturó dos
# veces (Ximena en Python básico), que es la que provoca el síntoma.
from sqlalchemy import text

from basedatos import Sesion
from modelos import Alumno, Curso, Inscripcion

sesion = Sesion()
sesion.execute(text("TRUNCATE inscripciones, tareas, cursos, alumnos RESTART IDENTITY CASCADE"))
sesion.commit()

ximena, karla, bruno, regina, fernanda = alumnos = [
    Alumno(nombre="Ximena Ruvalcaba", email="ximena@inadaptados.mx"),
    Alumno(nombre="Karla Pedroza", email="karla@inadaptados.mx"),
    Alumno(nombre="Bruno Salas", email="bruno@inadaptados.mx"),
    Alumno(nombre="Regina Alvarado", email="regina@inadaptados.mx"),
    Alumno(nombre="Fernanda Ocampo", email="fernanda@inadaptados.mx"),
]
python_basico, bases_de_datos, ingles = cursos = [
    Curso(nombre="Python básico", profesor="Rodrigo Delgado"),
    Curso(nombre="Bases de datos", profesor="Ana Cardona"),
    Curso(nombre="Inglés técnico", profesor="Laura Méndez"),
]
sesion.add_all(alumnos + cursos)
sesion.commit()

for alumno, curso in [
    (ximena, python_basico), (ximena, bases_de_datos),
    (karla, python_basico), (karla, ingles),
    (bruno, ingles), (bruno, python_basico),
    (regina, bases_de_datos), (regina, ingles),
    (ximena, python_basico),  # la captura repetida
]:
    sesion.add(Inscripcion(alumno_id=alumno.id, curso_id=curso.id))
    sesion.commit()

print("Alumnos:", sesion.query(Alumno).count(), "| Cursos:", sesion.query(Curso).count(),
      "| Inscripciones:", sesion.query(Inscripcion).count())
sesion.close()
