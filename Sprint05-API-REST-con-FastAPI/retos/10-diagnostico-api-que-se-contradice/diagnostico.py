# diagnostico.py — el archivo de la compañera, tal como llegó (RECONSTRUIDO:
# no venía con el material; reproduce el síntoma que describe el enunciado).

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from basedatos import obtener_sesion
from esquemas import TareaActualizar, TareaCrear, TareaLeer
from modelos import Alumno, Tarea

app = FastAPI(title="Sistema de Gestión de Inadaptados", version="6.2")


@app.get("/")
def raiz():
    return {"mensaje": "Sistema de Gestión de Inadaptados, en línea"}


def buscar(sesion: Session, tarea_id: int) -> Tarea:
    tarea = sesion.get(Tarea, tarea_id)
    if tarea is None:
        raise HTTPException(status_code=404, detail=f"No existe una tarea con el número {tarea_id}")
    return tarea


@app.get("/tareas", response_model=list[TareaLeer])
def listar_tareas(sesion: Session = Depends(obtener_sesion)):
    return sesion.query(Tarea).order_by(Tarea.id).all()


@app.get("/tareas/{tarea_id}", response_model=TareaLeer)
def obtener_tarea(tarea_id: int, sesion: Session = Depends(obtener_sesion)):
    return buscar(sesion, tarea_id)


@app.post("/tareas", response_model=TareaLeer, status_code=201)
def crear_tarea(datos: TareaCrear, sesion: Session = Depends(obtener_sesion)):
    if sesion.get(Alumno, datos.alumno_id) is None:
        raise HTTPException(status_code=400, detail=f"No existe un alumno con el número {datos.alumno_id}")
    tarea = Tarea(**datos.model_dump())
    sesion.add(tarea)
    sesion.flush()  # le da su número... y la petición termina sin commit
    return tarea


@app.put("/tareas/{tarea_id}", response_model=TareaLeer)
def actualizar_tarea(tarea_id: int, datos: TareaActualizar, sesion: Session = Depends(obtener_sesion)):
    tarea = buscar(sesion, tarea_id)
    tarea.descripcion = datos.descripcion
    tarea.completada = datos.completada
    sesion.commit()
    return tarea


@app.delete("/tareas/{tarea_id}", status_code=204)
def borrar_tarea(tarea_id: int, sesion: Session = Depends(obtener_sesion)):
    sesion.delete(buscar(sesion, tarea_id))
    sesion.commit()
