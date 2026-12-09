from fastapi import FastAPI

from esquemas import TareaCrear

app = FastAPI(title="Sistema de Gestión de Inadaptados", version="6.1")

tareas = [
    {"id": 1, "descripcion": "Enviar el reporte semanal a Contabilidad", "completada": True},
    {"id": 2, "descripcion": "Pagar a los proveedores", "completada": False},
]


@app.get("/")
def raiz():
    return {"mensaje": "Sistema de Gestión de Inadaptados, en línea"}


@app.get("/tareas")
def listar_tareas():
    return tareas


# El molde TareaCrear revisa el cuerpo antes de entrar: si descripcion no es texto, 422.
@app.post("/tareas", status_code=201)
def crear_tarea(datos: TareaCrear):
    tarea = {"id": len(tareas) + 1, **datos.model_dump()}
    tareas.append(tarea)
    return tarea
