# PASO 4b · Intentar provocar el problema otra vez: inscribir de nuevo a Ximena en Python básico.
from sqlalchemy.exc import IntegrityError

from basedatos import Sesion
from modelos import Inscripcion

sesion = Sesion()
sesion.add(Inscripcion(alumno_id=1, curso_id=1))
try:
    sesion.commit()
    print("Se guardó (la base NO la rechazó)")
except IntegrityError as error:
    sesion.rollback()
    print("La base la rechazó:")
    print(" ", str(error.orig).splitlines()[0])
    print(" ", str(error.orig).splitlines()[1])
sesion.close()
