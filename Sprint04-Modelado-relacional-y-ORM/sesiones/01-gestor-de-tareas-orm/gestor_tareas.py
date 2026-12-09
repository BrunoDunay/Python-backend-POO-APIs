from tarea import Tarea
from tarea_urgente import TareaUrgente


class TareaNoEncontradaError(Exception):
    pass


class GestorDeTareas:
    def __init__(self):
        self._tareas = []

    def agregar_tarea(self, descripcion):
        self._tareas.append(Tarea(descripcion))

    def agregar_tarea_urgente(self, descripcion, fecha_limite):
        self._tareas.append(TareaUrgente(descripcion, fecha_limite))

    def listar_tareas(self):
        for tarea in self._tareas:
            print(tarea.mostrar())

    def marcar_completada(self, indice):
        if indice >= len(self._tareas):
            raise TareaNoEncontradaError(f"No existe una tarea en la posición {indice}")
        self._tareas[indice].completar()

    def asignar_responsable(self, indice, responsable):
        if indice >= len(self._tareas):
            raise TareaNoEncontradaError(f"No existe una tarea en la posición {indice}")
        self._tareas[indice].asignar(responsable)

    def total_pendientes(self):
        pendientes = 0
        for tarea in self._tareas:
            if not tarea.completada:
                pendientes += 1
        return pendientes
