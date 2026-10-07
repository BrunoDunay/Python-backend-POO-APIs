from Semana02.gestor_de_tareas import GestorDeTareas

tareasKarla= GestorDeTareas()
tareasKarla.agregar_tarea("Lavar trastes")
tareasKarla.agregar_tarea("Estudiar")

tareasKarla.marcar_completada(0)
tareasKarla.listar_tarea()

tareasLuis = GestorDeTareas()
tareasLuis.agregar_tarea("Trapear")
tareasLuis.listar_tarea()