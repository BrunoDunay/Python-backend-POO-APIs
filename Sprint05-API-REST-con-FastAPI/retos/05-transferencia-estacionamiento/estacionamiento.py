# estacionamiento.py — TRANSFERENCIA: el estacionamiento de la plaza
# Se levanta con:  uvicorn estacionamiento:app --reload
# Sin base de datos: los 120 cajones viven en este archivo.
#
# DISEÑO, antes de escribir una ruta:
# 1. Recursos y direcciones:
#    - /cajones                      la colección de los 120 cajones (filtrable por piso y por libre)
#    - /cajones/{numero}             un cajón
#    - /cajones/{numero}/ocupacion   el carro que ocupa un cajón (existe solo mientras hay carro)
#    - /pisos/disponibilidad         cuántos libres hay en cada piso (lo único que pide la pantalla)
# 2. Verbos:
#    - pantalla de la entrada:  GET /pisos/disponibilidad
#    - guardias, entrada:       POST /cajones/{numero}/ocupacion  (nace una ocupación)
#    - guardias, salida:        DELETE /cajones/{numero}/ocupacion (la ocupación deja de existir)
#    - tablero de la oficina:   GET /cajones/{numero}  (y GET /cajones para revisar varios)
# 3. Códigos cuando sale bien: GET 200, POST 201, DELETE 204.
#    Cuando no: 404 si el cajón no existe, 409 si se quiere ocupar uno ocupado o liberar uno libre.

from datetime import datetime

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Estacionamiento de la plaza", version="1.0")

PISOS = 3
CAJONES_POR_PISO = 40

# Los 120 cajones: del 1 al 40 en el piso 1, del 41 al 80 en el 2 y del 81 al 120 en el 3.
cajones = {
    numero: {"numero": numero, "piso": (numero - 1) // CAJONES_POR_PISO + 1, "ocupado": False, "placa": None, "hora_entrada": None}
    for numero in range(1, PISOS * CAJONES_POR_PISO + 1)
}
# Algunos carros que ya estaban cuando abrimos:
for numero, placa in [(3, "AGS-123-A"), (17, "JAL-908-B"), (44, "AGS-555-C"), (90, "ZAC-201-D")]:
    cajones[numero].update(ocupado=True, placa=placa, hora_entrada="2026-03-16T08:15:00")


class Entrada(BaseModel):
    placa: str = Field(min_length=5, max_length=12)


class Cajon(BaseModel):
    numero: int
    piso: int
    ocupado: bool
    placa: str | None
    hora_entrada: str | None


class Disponibilidad(BaseModel):
    piso: int
    libres: int


def buscar(numero: int) -> dict:
    if numero not in cajones:
        raise HTTPException(status_code=404, detail=f"No existe el cajón {numero}")
    return cajones[numero]


# 200: una lectura. La pantalla solo necesita un número por piso, así que tiene su dirección.
@app.get("/pisos/disponibilidad", response_model=list[Disponibilidad])
def disponibilidad():
    return [
        {"piso": piso, "libres": sum(1 for c in cajones.values() if c["piso"] == piso and not c["ocupado"])}
        for piso in range(1, PISOS + 1)
    ]


# 200: lectura de la colección, con filtros opcionales para el tablero.
@app.get("/cajones", response_model=list[Cajon])
def listar_cajones(piso: int | None = None, libre: bool | None = None):
    lista = cajones.values()
    if piso is not None:
        lista = [c for c in lista if c["piso"] == piso]
    if libre is not None:
        lista = [c for c in lista if c["ocupado"] != libre]
    return list(lista)


# 200 con el detalle; 404 si el número no existe.
@app.get("/cajones/{numero}", response_model=Cajon)
def ver_cajon(numero: int):
    return buscar(numero)


# 201: nace una ocupación (el carro entró). 409 si el cajón ya tenía carro.
@app.post("/cajones/{numero}/ocupacion", response_model=Cajon, status_code=201)
def registrar_entrada(numero: int, entrada: Entrada):
    cajon = buscar(numero)
    if cajon["ocupado"]:
        raise HTTPException(status_code=409, detail=f"El cajón {numero} ya está ocupado por {cajon['placa']}")
    cajon.update(ocupado=True, placa=entrada.placa.upper(), hora_entrada=datetime.now().isoformat(timespec="seconds"))
    return cajon


# 204: la ocupación deja de existir (el carro salió) y no hay nada que devolver. 409 si estaba libre.
@app.delete("/cajones/{numero}/ocupacion", status_code=204)
def registrar_salida(numero: int):
    cajon = buscar(numero)
    if not cajon["ocupado"]:
        raise HTTPException(status_code=409, detail=f"El cajón {numero} ya estaba libre")
    cajon.update(ocupado=False, placa=None, hora_entrada=None)
