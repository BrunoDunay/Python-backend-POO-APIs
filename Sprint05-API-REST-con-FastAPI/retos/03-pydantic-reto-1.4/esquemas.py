from pydantic import BaseModel


class TareaCrear(BaseModel):
    descripcion: str
    completada: bool = False
