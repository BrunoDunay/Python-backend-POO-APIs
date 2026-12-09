# PASO 4a · Que la base diga la verdad de hoy: de cada pareja alumno-curso repetida
# se queda la inscripción más antigua (el id más bajo) y se borran las demás.
from sqlalchemy import func

from basedatos import Sesion
from modelos import Inscripcion

sesion = Sesion()
primeras = (
    sesion.query(func.min(Inscripcion.id))
    .group_by(Inscripcion.alumno_id, Inscripcion.curso_id)
)
repetidas = sesion.query(Inscripcion).filter(Inscripcion.id.not_in(primeras)).all()
print("Inscripciones repetidas encontradas:", [(i.id, i.alumno.nombre, i.curso.nombre) for i in repetidas])
for inscripcion in repetidas:
    sesion.delete(inscripcion)
sesion.commit()
print("Inscripciones que quedan:", sesion.query(Inscripcion).count())
sesion.close()
