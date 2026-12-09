
class Tarea:
    def __init__(self, description):
        self.description = description
        self.complete = False
        self.responsable = None

    def completed(self):
        self.complete = True

    def asignar(self, responsable):
        self.responsable = responsable

    def mostrar(self):
        estado = "completada" if self.complete else "pendiente"
        asignado = self.responsable.contacto() if self.responsable is not None else "N/A"
        return f"{self.description} - Estado: {estado} - Asignado: {asignado}"