from producto import Producto


class Inventario:
    def __init__(self, sucursal):
        self.sucursal = sucursal
        self._productos = []

    def agregar_producto(self, nombre, precio, cantidad):
        self._productos.append(Producto(nombre, precio, cantidad))

    def listar_productos(self):
        for producto in self._productos:
            print(f"{producto.nombre} - ${producto.precio} x {producto.cantidad} = ${producto.valor_total()}")

    def buscar(self, nombre):
        for producto in self._productos:
            if producto.nombre == nombre:
                return producto
        return None

    def vender(self, nombre, unidades):
        producto = self.buscar(nombre)
        if producto and producto.vender(unidades):
            print(f"Se vendieron {unidades} unidades de {nombre}.")
        elif not producto:
            print(f"No existe {nombre} en el centro.")
        elif producto and not producto.vender(unidades):
            print(f"No hay suficientes unidades de {nombre} para vender {unidades}.")

    def valor_total_inventario(self):
        total = sum(producto.valor_total() for producto in self._productos)
        return total

    def producto_mas_caro(self):
        if not self._productos:
            return None
        for producto in self._productos:
            if producto.precio == max(producto.precio for producto in self._productos):
                return producto