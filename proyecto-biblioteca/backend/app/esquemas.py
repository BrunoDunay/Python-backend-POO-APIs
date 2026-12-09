from pydantic import BaseModel, ConfigDict, Field, field_validator

# Deben coincidir con String(200) de libros.nombre y String(300) de libros.portada.
LARGO_MAXIMO_NOMBRE = 200
LARGO_MAXIMO_PORTADA = 300


def _nombre_no_vacio(nombre: str) -> str:
    if not nombre.strip():
        raise ValueError("El nombre del libro no puede estar vacío")
    return nombre


class AutorLeer(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nombre: str


class EditorialLeer(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nombre: str


class LibroLeer(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nombre: str
    autor_id: int
    editorial_id: int
    portada: str | None


class LibroCrear(BaseModel):
    nombre: str = Field(max_length=LARGO_MAXIMO_NOMBRE)
    autor_id: int
    editorial_id: int
    portada: str | None = Field(default=None, max_length=LARGO_MAXIMO_PORTADA)

    @field_validator("nombre")
    @classmethod
    def validar_nombre(cls, nombre: str) -> str:
        return _nombre_no_vacio(nombre)


class LibroActualizar(BaseModel):
    nombre: str | None = Field(default=None, max_length=LARGO_MAXIMO_NOMBRE)
    autor_id: int | None = None
    editorial_id: int | None = None
    portada: str | None = Field(default=None, max_length=LARGO_MAXIMO_PORTADA)

    @field_validator("nombre")
    @classmethod
    def validar_nombre(cls, nombre: str | None) -> str | None:
        return None if nombre is None else _nombre_no_vacio(nombre)


class Token(BaseModel):
    # Nombres en inglés porque los obliga el estándar OAuth2.
    access_token: str
    token_type: str
