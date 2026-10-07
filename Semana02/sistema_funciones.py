tareas = []

def agregar_tarea(descripcion):
    tareas.append({"descripcion": descripcion, "completada": False})

def marcar_completada(indice):
    tareas[indice]["completada"] = True

def listar_tareas():
    for t in tareas:
        estado = "completada" if t["completada"] else "pendiente"
        print(f"{t['descripcion']} - {estado}")

agregar_tarea("Lavar trastes")
agregar_tarea("Estudiar POO")
marcar_completada(0)
listar_tareas()