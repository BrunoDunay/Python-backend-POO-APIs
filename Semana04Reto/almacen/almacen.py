from excepciones import ProductoNoEncontradoError
from modelos import Producto, ProductoPerecedero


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
