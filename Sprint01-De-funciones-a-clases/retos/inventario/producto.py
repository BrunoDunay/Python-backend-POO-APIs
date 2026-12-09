class Producto:
    def __init__(self, nombre, precio, cantidad):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    def valor_total(self):
        return self.precio * self.cantidad

    def vender(self, unidades):
        if unidades <= self.cantidad:
            self.cantidad -= unidades
            return True
        return False