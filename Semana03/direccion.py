class Direccion:
    def __init__(self, calle, ciudad):
        self.calle = calle
        self.ciudad = ciudad

    def una_linea(self):
        return f"{self.calle}, {self.ciudad}"