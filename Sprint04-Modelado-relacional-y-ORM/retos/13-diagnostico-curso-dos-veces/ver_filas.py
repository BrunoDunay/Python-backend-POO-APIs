# PASO 3 · Experimento mínimo: las filas tal como están guardadas, no los totales.
from basedatos import Sesion
from modelos import Inscripcion

sesion = Sesion()
for inscripcion in sesion.query(Inscripcion).order_by(Inscripcion.alumno_id, Inscripcion.curso_id, Inscripcion.id).all():
    print(f"  id={inscripcion.id}  alumno_id={inscripcion.alumno_id} ({inscripcion.alumno.nombre})  "
          f"curso_id={inscripcion.curso_id} ({inscripcion.curso.nombre})")
sesion.close()
