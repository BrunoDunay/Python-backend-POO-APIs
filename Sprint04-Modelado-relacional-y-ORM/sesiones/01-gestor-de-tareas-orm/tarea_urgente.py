from tarea import Tarea


class TareaUrgente(Tarea):
    def __init__(self, descripcion, fecha_limite):
        super().__init__(descripcion)
        self.fecha_limite = fecha_limite

    def mostrar(self):
        return f"¡URGENTE! {super().mostrar()} (vence el {self.fecha_limite})"
