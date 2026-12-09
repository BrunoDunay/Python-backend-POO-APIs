# api.py — Reto 1.1 · Ximena quiere ver su proyecto contestar desde el navegador
#
# Se levanta con:  uvicorn api:app --reload
# Todo corre sobre este archivo: no hace falta la base de datos ni tu v6.

from fastapi import FastAPI

app = FastAPI(title="Sistema de Gestión de Inadaptados", version="6.1")


@app.get("/")
def raiz():
    return {"mensaje": "Sistema de Gestión de Inadaptados, en línea"}


# El recurso que va a exponer la API y la versión del proyecto.
# (Otra función con otro nombre: dos funciones no pueden llamarse igual en el mismo archivo.)
@app.get("/estado")
def estado():
    return {"recurso": "tareas", "version": "6.1"}
