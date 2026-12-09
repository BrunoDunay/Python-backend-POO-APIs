from tarea import Tarea
from tarea_urgente import TareaUrgente


class TareaNoEncontradaError(Exception):
    pass


class GestorDeTareas:
    def __init__(self):
        self.tareas = []

    def agregar_tarea(self, descripcion):
        self.tareas.append(Tarea(descripcion))

    def agregar_tarea_urgente(self, descripcion, fecha_limite):
        self.tareas.append(TareaUrgente(descripcion, fecha_limite))

    def listar_tareas(self):
        for tarea in self.tareas:
            print(tarea.mostrar())

    def marcar_completada(self, indice):
        if indice >= len(self.tareas):
            raise TareaNoEncontradaError(f"No existe una tarea en la posición {indice}")
        self.tareas[indice].completed()

    def asignar_responsable(self, indice, responsable):
        if indice >= len(self.tareas):
            raise TareaNoEncontradaError(f"No existe una tarea en la posición {indice}")
        self.tareas[indice].asignar(responsable)

    def total_pendientes(self):
        pendientes = 0
        for tarea in self.tareas:
            if not tarea.complete:
                pendientes += 1
        return pendientes