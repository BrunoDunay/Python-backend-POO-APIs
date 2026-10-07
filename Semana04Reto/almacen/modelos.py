from excepciones import ExistenciasInsuficientesError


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
