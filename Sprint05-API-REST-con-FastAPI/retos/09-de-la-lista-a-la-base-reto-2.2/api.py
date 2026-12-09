from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from basedatos import obtener_sesion
from modelos import Tarea

from esquemas import TareaActualizar, TareaCrear, TareaLeer

app = FastAPI(title="Sistema de Gestión de Inadaptados", version="6.2")

# Todavía en memoria: esta lista muere cuando se apaga el servidor.
tareas = [
    {"id": 1, "descripcion": "Enviar el reporte semanal a Contabilidad", "completada": True},
    {"id": 2, "descripcion": "Pagar a los proveedores", "completada": False},
]


@app.get("/")
def raiz():
    return {"mensaje": "Sistema de Gestión de Inadaptados, en línea"}


def buscar(tarea_id: int) -> dict:
    for tarea in tareas:
        if tarea["id"] == tarea_id:
            return tarea
    raise HTTPException(status_code=404, detail=f"No existe una tarea con el número {tarea_id}")


# GET /tareas — 200 con la lista completa. Este es el único endpoint que ya lee de la base;
# los otros cuatro siguen con la lista en memoria.
@app.get("/tareas", response_model=list[TareaLeer])
def listar_tareas(sesion: Session = Depends(obtener_sesion)):
    return sesion.query(Tarea).order_by(Tarea.id).all()


# GET /tareas/{tarea_id} — 200 con la tarea; 404 si ese número no existe.
@app.get("/tareas/{tarea_id}", response_model=TareaLeer)
def obtener_tarea(tarea_id: int):
    return buscar(tarea_id)


# POST /tareas — 201: nació un recurso con número nuevo. Si la forma no es la del molde, 422.
@app.post("/tareas", response_model=TareaLeer, status_code=201)
def crear_tarea(datos: TareaCrear):
    tarea = {"id": max((t["id"] for t in tareas), default=0) + 1, **datos.model_dump()}
    tareas.append(tarea)
    return tarea


# PUT /tareas/{tarea_id} — 200 con la tarea actualizada; 404 si no existe; 422 si la forma no es.
@app.put("/tareas/{tarea_id}", response_model=TareaLeer)
def actualizar_tarea(tarea_id: int, datos: TareaActualizar):
    tarea = buscar(tarea_id)
    tarea.update(datos.model_dump())
    return tarea


# DELETE /tareas/{tarea_id} — 204 sin cuerpo; 404 si no existe.
@app.delete("/tareas/{tarea_id}", status_code=204)
def borrar_tarea(tarea_id: int):
    tareas.remove(buscar(tarea_id))
