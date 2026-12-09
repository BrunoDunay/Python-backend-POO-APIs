# Reto 2.2 — mudar la tabla heredada inscripciones_mal_hechas (8 filas)
# a las tres tablas normalizadas: alumnos, cursos e inscripciones.
from sqlalchemy import text

from basedatos import Sesion
from modelos import Alumno, Curso, Inscripcion

sesion = Sesion()

filas = sesion.execute(
    text("SELECT alumno_nombre, alumno_email, curso_nombre, curso_profesor "
         "FROM inscripciones_mal_hechas ORDER BY id")
).all()
print("Filas de la tabla mal hecha:", len(filas))

# 1. Un Alumno por persona distinta y un Curso por curso distinto.
#    Los diccionarios recuerdan cuáles ya se crearon (la llave es el correo o el nombre del curso).
alumnos = {}
cursos = {}
for alumno_nombre, alumno_email, curso_nombre, curso_profesor in filas:
    if alumno_email not in alumnos:
        alumnos[alumno_email] = Alumno(nombre=alumno_nombre, email=alumno_email)
    if curso_nombre not in cursos:
        cursos[curso_nombre] = Curso(nombre=curso_nombre, profesor=curso_profesor)

# 2. Un commit para que alumnos y cursos reciban su id.
sesion.add_all(list(alumnos.values()) + list(cursos.values()))
sesion.commit()

# 3. Otra vuelta: una Inscripcion por renglón, con los id que ya existen.
for _, alumno_email, curso_nombre, _ in filas:
    sesion.add(Inscripcion(alumno_id=alumnos[alumno_email].id, curso_id=cursos[curso_nombre].id))

# 4. Otro commit.
sesion.commit()

print("alumnos:", sesion.query(Alumno).count())
print("cursos:", sesion.query(Curso).count())
print("inscripciones:", sesion.query(Inscripcion).count())

for curso in sesion.query(Curso).order_by(Curso.id).all():
    print(f"{curso.nombre} ({curso.profesor}): "
          f"{[alumno.nombre for alumno in curso.alumnos]}")

sesion.close()
