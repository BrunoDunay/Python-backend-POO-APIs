class ProductoNoEncontradoError(Exception):
    """No hay ningún producto en la posición que se pidió."""

    def __init__(self, indice):
        super().__init__(f"No existe un producto en la posición {indice}")


class ExistenciasInsuficientesError(Exception):
    """Se pidieron más piezas de las que hay en existencia."""

    def __init__(self, nombre, cantidad, existencias):
        super().__init__(
            f"Se pidieron {cantidad} de {nombre} y solo hay {existencias}"
        )


class Proveedor:
    def __init__(self, empresa, telefono):
        self.empresa = empresa
        self.telefono = telefono

    def contacto(self):
        return f"{self.empresa} (tel. {self.telefono})"


class Producto:
    def __init__(self, nombre, existencias, precio):
        self.nombre = nombre
        self.existencias = existencias
        self.precio = precio
        self.proveedor = None

    def surtido_por(self, proveedor):
        self.proveedor = proveedor

    def vender(self, cantidad):
        if cantidad > self.existencias:
            raise ExistenciasInsuficientesError(
                self.nombre, cantidad, self.existencias
            )
        self.existencias -= cantidad

    def mostrar(self):
        return f"{self.nombre} - {self.existencias} en existencia a ${self.precio:.2f}"


class ProductoPerecedero(Producto):
    def __init__(self, nombre, existencias, precio, caducidad):
        super().__init__(nombre, existencias, precio)
        self.caducidad = caducidad

    def mostrar(self):
        return f"{super().mostrar()} (caduca el {self.caducidad})"


class Almacen:
    def __init__(self):
        self._productos = []

    def agregar_producto(self, nombre, existencias, precio):
        self._productos.append(Producto(nombre, existencias, precio))

    def agregar_perecedero(self, nombre, existencias, precio, caducidad):
        self._productos.append(
            ProductoPerecedero(nombre, existencias, precio, caducidad)
        )

    def listar_productos(self):
        for producto in self._productos:
            print(producto.mostrar())

    def vender(self, indice, cantidad):
        self._buscar(indice).vender(cantidad)

    def valor_total(self):
        return sum(p.existencias * p.precio for p in self._productos)

    def _buscar(self, indice):
        if indice < 0 or indice >= len(self._productos):
            raise ProductoNoEncontradoError(indice)
        return self._productos[indice]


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
