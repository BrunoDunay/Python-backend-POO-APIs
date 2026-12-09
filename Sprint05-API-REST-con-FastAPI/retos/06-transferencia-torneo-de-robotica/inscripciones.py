# inscripciones.py — TRANSFERENCIA: el torneo de robótica
# Se levanta con:  uvicorn inscripciones:app --reload
#
# CUÁNTOS MOLDES: dos. Uno para lo que entra (EquipoInscripcion) y otro para lo que sale en el
# listado público (EquipoPublico). No alcanza con uno por dos campos que van en sentidos
# contrarios: «pagado» sale pero no entra (lo decide la tesorería) y «correo_contacto» entra
# pero no sale (es privado).

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Torneo de robótica · inscripciones", version="1.0")

CATEGORIAS_ABIERTAS = ["sumo", "seguidor de línea", "rescate"]


class EquipoInscripcion(BaseModel):
    """Lo que manda quien inscribe. No trae pagado: si lo manda, se ignora."""

    nombre: str = Field(min_length=2, max_length=60)
    escuela: str = Field(min_length=2, max_length=100)
    correo_contacto: str = Field(pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
    integrantes: int = Field(ge=2, le=6)
    categoria: str


class EquipoPublico(BaseModel):
    """Lo que ve cualquiera en el listado. No trae correo_contacto."""

    id: int
    nombre: str
    escuela: str
    integrantes: int
    categoria: str
    pagado: bool


equipos = [
    {"id": 1, "nombre": "Los Tornillos", "escuela": "Secundaria Técnica 14", "correo_contacto": "tornillos@escuela14.mx",
     "integrantes": 4, "categoria": "sumo", "pagado": True},
]


# 201: se crea un equipo. pagado siempre arranca en False; correo_contacto se guarda pero no sale.
@app.post("/equipos", response_model=EquipoPublico, status_code=201)
def inscribir(datos: EquipoInscripcion):
    # El molde no sabe qué categorías están abiertas: eso se revisa a mano.
    if datos.categoria.strip().lower() not in CATEGORIAS_ABIERTAS:
        raise HTTPException(status_code=422, detail=f"La categoría «{datos.categoria}» no está abierta. Abiertas: {', '.join(CATEGORIAS_ABIERTAS)}")
    equipo = {"id": max(e["id"] for e in equipos) + 1, **datos.model_dump(), "pagado": False}
    equipo["categoria"] = equipo["categoria"].strip().lower()
    equipos.append(equipo)
    return equipo


# 200: el listado público. response_model=EquipoPublico deja fuera el correo de todos.
@app.get("/equipos", response_model=list[EquipoPublico])
def listar_equipos():
    return equipos


# 200: la tesorería marca el pago (es la única forma de cambiar pagado). 404 si no existe.
@app.put("/equipos/{equipo_id}/pago", response_model=EquipoPublico)
def marcar_pagado(equipo_id: int):
    for equipo in equipos:
        if equipo["id"] == equipo_id:
            equipo["pagado"] = True
            return equipo
    raise HTTPException(status_code=404, detail=f"No existe el equipo {equipo_id}")
