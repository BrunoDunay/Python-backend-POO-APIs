# api.py — Reto 1.3 · Regina quiere una sola dirección que sirva para las cuatro cosas
#
# Se levanta con:  uvicorn api:app --reload
# Todo corre sobre una lista escrita a mano; se prueba desde /docs.

from fastapi import FastAPI, HTTPException

app = FastAPI(title="Sistema de Gestión de Inadaptados", version="6.1")

tareas = [
    {"id": 1, "descripcion": "Enviar el reporte semanal a Contabilidad", "completada": True},
    {"id": 2, "descripcion": "Pagar a los proveedores", "completada": False},
]


@app.get("/")
def raiz():
    return {"mensaje": "Sistema de Gestión de Inadaptados, en línea"}


# GET /tareas — 200 OK: es una lectura que salió bien y devuelve la lista en el cuerpo.
@app.get("/tareas")
def listar_tareas():
    return tareas


# POST /tareas — 201 Created: no solo salió bien, además nació un recurso nuevo con su número.
@app.post("/tareas", status_code=201)
def crear_tarea(datos: dict):
    tarea = {"id": max((t["id"] for t in tareas), default=0) + 1, **datos}
    tareas.append(tarea)
    return tarea


# PUT /tareas/{tarea_id} — 200 OK con la tarea ya cambiada; 404 si ese número no existe.
@app.put("/tareas/{tarea_id}")
def actualizar_tarea(tarea_id: int, datos: dict):
    for tarea in tareas:
        if tarea["id"] == tarea_id:
            tarea.update(datos)
            tarea["id"] = tarea_id
            return tarea
    raise HTTPException(status_code=404, detail=f"No existe una tarea con el número {tarea_id}")


# DELETE /tareas/{tarea_id} — 204 No Content: se borró y no hay nada que devolver; 404 si no existe.
@app.delete("/tareas/{tarea_id}", status_code=204)
def borrar_tarea(tarea_id: int):
    for tarea in tareas:
        if tarea["id"] == tarea_id:
            tareas.remove(tarea)
            return None
    raise HTTPException(status_code=404, detail=f"No existe una tarea con el número {tarea_id}")
