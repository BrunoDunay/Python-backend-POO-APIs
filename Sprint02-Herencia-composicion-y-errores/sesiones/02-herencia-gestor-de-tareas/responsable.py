class Responsable:
    def __init__(self, nombre, correo):
        self.nombre = nombre
        self.correo = correo

    def contacto(self):
        return f"{self.nombre} ({self.correo})"