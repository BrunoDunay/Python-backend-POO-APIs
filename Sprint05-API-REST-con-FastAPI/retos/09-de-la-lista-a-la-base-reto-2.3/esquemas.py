from pydantic import BaseModel, ConfigDict


class TareaCrear(BaseModel):
    descripcion: str
    alumno_id: int  # el número del dueño es obligatorio: en la tabla toda tarea tiene dueño
    completada: bool = False


class TareaActualizar(BaseModel):
    descripcion: str
    completada: bool


class TareaLeer(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    descripcion: str
    completada: bool
    # Columnas que la tabla tiene y la lista en memoria no tenía:
    alumno_id: int
    tipo: str
    fecha_limite: str | None = None  # solo las urgentes la traen
