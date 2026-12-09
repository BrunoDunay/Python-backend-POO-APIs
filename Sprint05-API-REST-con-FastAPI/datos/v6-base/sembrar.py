# sembrar.py — dos alumnos y tres tareas para empezar (borra lo que hubiera).
from sqlalchemy import text

from basedatos import Sesion
from modelos import Alumno, Tarea, TareaUrgente

sesion = Sesion()
sesion.execute(text("TRUNCATE inscripciones, tareas, cursos, alumnos RESTART IDENTITY CASCADE"))
ximena = Alumno(nombre="Ximena Ruvalcaba", email="ximena@inadaptados.mx")
karla = Alumno(nombre="Karla Pedroza", email="karla@inadaptados.mx")
sesion.add_all([
    ximena, karla,
    Tarea(descripcion="Enviar el reporte semanal a Contabilidad", completada=True, alumno=ximena),
    Tarea(descripcion="Pagar a los proveedores", alumno=karla),
    TareaUrgente(descripcion="Depositar la nómina", fecha_limite="jueves", alumno=ximena),
])
sesion.commit()
print("Sembrado:", sesion.query(Alumno).count(), "alumnos y", sesion.query(Tarea).count(), "tareas")
sesion.close()
