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
