# sembrar.py — paso 3: datos de la libreta, antes de que llegue la columna nueva.
from datetime import date

from basedatos import Sesion
from modelos import Prestamo, Socio

sesion = Sesion()
dona_lupe = Socio(nombre="Guadalupe Torres", credencial="SOM-001")
memo = Socio(nombre="Guillermo Pech", credencial="SOM-002")
ines = Socio(nombre="Inés Varela", credencial="SOM-003")
sesion.add_all([dona_lupe, memo, ines])
sesion.add_all([
    Prestamo(socio=dona_lupe, titulo="Pedro Páramo", fecha_salida=date(2026, 3, 2)),
    Prestamo(socio=dona_lupe, titulo="Balún Canán", fecha_salida=date(2026, 3, 9)),
    Prestamo(socio=memo, titulo="El principito", fecha_salida=date(2026, 3, 4)),
    Prestamo(socio=memo, titulo="Aura", fecha_salida=date(2026, 3, 11)),
    Prestamo(socio=ines, titulo="Como agua para chocolate", fecha_salida=date(2026, 3, 5)),
    Prestamo(socio=ines, titulo="Los de abajo", fecha_salida=date(2026, 3, 12)),
])
sesion.commit()
print("Socios:", sesion.query(Socio).count(), "| Préstamos:", sesion.query(Prestamo).count())
sesion.close()
