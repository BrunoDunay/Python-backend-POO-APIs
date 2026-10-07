from almacen import Almacen
from excepciones import ExistenciasInsuficientesError, ProductoNoEncontradoError
from modelos import Producto, Proveedor

almacen = Almacen()
almacen.agregar_producto("Cuaderno profesional", 40, 38.5)
almacen.agregar_perecedero("Pegamento en barra", 25, 22.0, "31/03/2027")
almacen.agregar_producto("Caja de plumas azules", 12, 64.0)
almacen.vender(0, 5)
almacen.listar_productos()
print(f"Valor del inventario: ${almacen.valor_total():.2f}")

pedidos = [(2, 3), (7, 1), (-1, 2), (1, 30), (1, 25)]
for indice, cantidad in pedidos:
    try:
        almacen.vender(indice, cantidad)
        print(f"Venta registrada: {cantidad} piezas de la posición {indice}")
    except ProductoNoEncontradoError as error:
        print("Aviso:", error)
    except ExistenciasInsuficientesError as error:
        print("Sin existencias:", error)

papeleria_central = Proveedor("Papelería Central del Bajío", "449 915 2040")
cuaderno = Producto("Cuaderno de dibujo", 10, 55.0)
cuaderno.surtido_por(papeleria_central)
print(cuaderno.proveedor.contacto())
print("El almacén cerró sin caerse")
