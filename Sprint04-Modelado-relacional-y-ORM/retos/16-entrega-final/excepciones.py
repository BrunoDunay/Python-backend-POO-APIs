class TareaNoEncontradaError(Exception):
    """Se pidió una tarea con un número que no existe."""


class InscripcionRepetidaError(Exception):
    """La misma persona ya está inscrita en ese curso."""
