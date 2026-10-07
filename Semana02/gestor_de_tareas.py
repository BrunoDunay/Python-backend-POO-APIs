from Semana01.task import Task

class GestorDeTareas:
    def __init__(self):
        self.tareas = []

    def agregar_tarea(self, descripcion):
        self.tareas.append(Task(descripcion))

    def listar_tarea(self):
        for tarea in self.tareas:
            estado = "completada" if tarea.complete else "pendiente"
            print(f"{tarea.description} - {estado}")

    def marcar_completada(self, indice):
        self.tareas[indice].completed()