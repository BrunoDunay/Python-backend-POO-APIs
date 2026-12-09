# taller_pruebas.py — da de alta clientes, bicicletas y reparaciones, y contesta las cinco preguntas.
from sqlalchemy import func

from taller_modelos import Bicicleta, Cliente, Reparacion, Sesion

sesion = Sesion()

lucia = Cliente(nombre="Lucía Ortega", telefono="449 201 1001")
mateo = Cliente(nombre="Mateo Ibarra", telefono="449 201 2002")
renata = Cliente(nombre="Renata Solís", telefono="449 201 3003")

# Lucía deja dos bicicletas.
ruta = Bicicleta(descripcion="Benotto de ruta, roja", cliente=lucia)
plegable = Bicicleta(descripcion="Plegable gris", cliente=lucia)
montana = Bicicleta(descripcion="Montaña Mercurio, negra", cliente=mateo)
urbana = Bicicleta(descripcion="Urbana azul con canastilla", cliente=renata)
bmx = Bicicleta(descripcion="BMX verde", cliente=mateo)

sesion.add_all([lucia, mateo, renata])
sesion.add_all(
    [
        # La de ruta de Lucía lleva tres reparaciones.
        Reparacion(trabajo="Cambio de cámara trasera", cobro=120, entregada=True, bicicleta=ruta),
        Reparacion(trabajo="Ajuste de frenos", cobro=90, entregada=True, bicicleta=ruta),
        Reparacion(trabajo="Cambio de cadena", cobro=350, bicicleta=ruta),
        Reparacion(trabajo="Enderezar el rin delantero", cobro=200, bicicleta=plegable),
        Reparacion(trabajo="Servicio completo", cobro=600, entregada=True, bicicleta=montana),
        Reparacion(trabajo="Cambio de llantas", cobro=480, bicicleta=montana),
        Reparacion(trabajo="Ajuste de cambios", cobro=150, entregada=True, bicicleta=urbana),
        Reparacion(trabajo="Cambio de pedales", cobro=180, bicicleta=bmx),
    ]
)
sesion.commit()

print("1. ¿Qué bicicletas me dejó esta persona? (", lucia.nombre, ")")
for bicicleta in lucia.bicicletas:
    print("   -", bicicleta.descripcion)

print("2. ¿De quién es esta bicicleta y cuál es su teléfono? (", montana.descripcion, ")")
print("   ", montana.cliente.nombre, "-", montana.cliente.telefono)

print("3. ¿Qué reparaciones lleva esta bicicleta desde que la conozco? (", ruta.descripcion, ")")
for reparacion in ruta.reparaciones:
    estado = "entregada" if reparacion.entregada else "en el taller"
    print(f"   - {reparacion.trabajo}: ${reparacion.cobro} ({estado})")

print("4. ¿Cuántas reparaciones tengo sin entregar en todo el taller?")
sin_entregar = sesion.query(func.count(Reparacion.id)).filter_by(entregada=False).scalar()
print("   ", sin_entregar)

print("5. ¿Cuánto he cobrado en total por las reparaciones de este cliente? (", lucia.nombre, ")")
# La base suma; .has() navega la relación con un EXISTS: ningún JOIN escrito a mano.
total = (
    sesion.query(func.sum(Reparacion.cobro))
    .filter(Reparacion.bicicleta.has(Bicicleta.cliente_id == lucia.id))
    .scalar()
)
print(f"    ${total}")

sesion.close()
