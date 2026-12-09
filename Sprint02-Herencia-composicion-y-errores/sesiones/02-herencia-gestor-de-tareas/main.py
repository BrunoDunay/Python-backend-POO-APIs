from gestor_de_tareas import GestorDeTareas, TareaNoEncontradaError
from responsable import Responsable


try:
    gestor = GestorDeTareas()

    gestor.agregar_tarea("Entregar el corte de caja a Ximena")
    gestor.agregar_tarea("Llamar a Karla por el pedido de papelería")
    gestor.agregar_tarea_urgente("Depositar la nómina", "jueves")

    gestor.marcar_completada(0)
    gestor.marcar_completada(1)

    karla = Responsable("Karla", "karla@inadaptados.com")
    gestor.agregar_tarea("Revisar clases")
    gestor.asignar_responsable(3, karla)

    print("Pendientes:" , gestor.total_pendientes())
    gestor.listar_tareas()

except TareaNoEncontradaError as error:
    print(f"Aviso: {error}")


