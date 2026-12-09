from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class LibroCrear(BaseModel):
    titulo: str = Field(min_length=1, max_length=200)
    autor: str = Field(min_length=1, max_length=100)


class LibroLeer(LibroCrear):
    model_config = ConfigDict(from_attributes=True)
    id: int


class PersonaCrear(BaseModel):
    nombre: str = Field(min_length=1, max_length=100)


class PersonaLeer(PersonaCrear):
    model_config = ConfigDict(from_attributes=True)
    id: int


class PrestamoCrear(BaseModel):
    libro_id: int
    persona_id: int


class PrestamoLeer(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    libro_id: int
    persona_id: int
    fecha_salida: date
    fecha_devolucion: date | None
