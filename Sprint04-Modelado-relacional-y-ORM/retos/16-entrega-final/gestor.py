from sqlalchemy.exc import IntegrityError

from excepciones import InscripcionRepetidaError, TareaNoEncontradaError
from modelos import Inscripcion, Tarea, TareaUrgente


class GestorDeTareas:
    """El mismo gestor de siempre, ahora sobre una sesión: guarda en PostgreSQL."""

    def __init__(self, sesion):
        self._sesion = sesion

    def agregar_tarea(self, descripcion, alumno):
        tarea = Tarea(descripcion=descripcion, alumno=alumno)
        self._sesion.add(tarea)
        self._sesion.commit()
        return tarea

    def agregar_urgente(self, descripcion, fecha_limite, alumno):
        tarea = TareaUrgente(descripcion=descripcion, fecha_limite=fecha_limite, alumno=alumno)
        self._sesion.add(tarea)
        self._sesion.commit()
        return tarea

    def listar_tareas(self):
        for tarea in self._sesion.query(Tarea).order_by(Tarea.id).all():
            print(" ", tarea.mostrar())

    def marcar_completada(self, tarea_id):
        tarea = self._sesion.get(Tarea, tarea_id)
        if tarea is None:
            raise TareaNoEncontradaError(f"No existe una tarea con el número {tarea_id}")
        tarea.completar()
        self._sesion.commit()

    def total_pendientes(self):
        return self._sesion.query(Tarea).filter_by(completada=False).count()

    def inscribir(self, alumno, curso):
        """Inscribe sin repetir: si la base rechaza la pareja, deshace y avisa con un error propio."""
        inscripcion = Inscripcion(alumno=alumno, curso=curso)
        self._sesion.add(inscripcion)
        try:
            self._sesion.commit()
        except IntegrityError:
            self._sesion.rollback()
            raise InscripcionRepetidaError(f"{alumno.nombre} ya está inscrito en {curso.nombre}") from None
        return inscripcion
