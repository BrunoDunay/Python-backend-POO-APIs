from pydantic import BaseModel, ConfigDict

# Son tres moldes y no uno porque cada momento pide cosas distintas: al crear, el número
# todavía no existe y completada puede omitirse; al actualizar se mandan los datos completos;
# y lo que sale siempre lleva el número que puso el servidor. Con un solo molde, el cliente
# tendría que inventar un id al crear, o la respuesta podría salir sin él.


class TareaCrear(BaseModel):
    descripcion: str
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
