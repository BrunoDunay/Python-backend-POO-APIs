# api.py — La biblioteca del barrio presta libros (ya no en una libreta).
# Se levanta con:  uvicorn api:app --reload
from datetime import date

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from basedatos import obtener_sesion
from esquemas import LibroCrear, LibroLeer, PersonaCrear, PersonaLeer, PrestamoCrear, PrestamoLeer
from modelos import Libro, Persona, Prestamo

app = FastAPI(title="Biblioteca del barrio", version="1.0")


def buscar(sesion: Session, modelo, registro_id: int, que: str):
    registro = sesion.get(modelo, registro_id)
    if registro is None:
        raise HTTPException(status_code=404, detail=f"No existe {que} con el número {registro_id}")
    return registro


# ---- Dar de alta libros y personas

@app.post("/libros", response_model=LibroLeer, status_code=201)
def crear_libro(datos: LibroCrear, sesion: Session = Depends(obtener_sesion)):
    libro = Libro(**datos.model_dump())
    sesion.add(libro)
    sesion.commit()
    return libro


@app.get("/libros", response_model=list[LibroLeer])
def listar_libros(sesion: Session = Depends(obtener_sesion)):
    return sesion.query(Libro).order_by(Libro.id).all()


@app.post("/personas", response_model=PersonaLeer, status_code=201)
def crear_persona(datos: PersonaCrear, sesion: Session = Depends(obtener_sesion)):
    persona = Persona(**datos.model_dump())
    sesion.add(persona)
    sesion.commit()
    return persona


# ---- Préstamos: un recurso con dirección propia

# 201: nace un préstamo. 404 si el libro o la persona no existen; 409 si el libro ya está prestado.
@app.post("/prestamos", response_model=PrestamoLeer, status_code=201)
def prestar(datos: PrestamoCrear, sesion: Session = Depends(obtener_sesion)):
    libro = buscar(sesion, Libro, datos.libro_id, "un libro")
    buscar(sesion, Persona, datos.persona_id, "una persona")
    if any(p.fecha_devolucion is None for p in libro.prestamos):
        raise HTTPException(status_code=409, detail=f"«{libro.titulo}» ya está prestado: primero tiene que devolverse")
    prestamo = Prestamo(**datos.model_dump())
    sesion.add(prestamo)
    sesion.commit()
    return prestamo


# 200: el préstamo se cierra con su fecha de devolución (no se borra: es historia). 409 si ya se devolvió.
@app.put("/prestamos/{prestamo_id}/devolucion", response_model=PrestamoLeer)
def devolver(prestamo_id: int, sesion: Session = Depends(obtener_sesion)):
    prestamo = buscar(sesion, Prestamo, prestamo_id, "un préstamo")
    if prestamo.fecha_devolucion is not None:
        raise HTTPException(status_code=409, detail=f"El préstamo {prestamo_id} ya se devolvió el {prestamo.fecha_devolucion}")
    prestamo.fecha_devolucion = date.today()
    sesion.commit()
    return prestamo


# 200: los libros prestados ahora mismo (activos=true) o todos los préstamos.
@app.get("/prestamos", response_model=list[PrestamoLeer])
def listar_prestamos(activos: bool = False, sesion: Session = Depends(obtener_sesion)):
    consulta = sesion.query(Prestamo).order_by(Prestamo.id)
    if activos:
        consulta = consulta.filter(Prestamo.fecha_devolucion.is_(None))
    return consulta.all()


# 200: todo lo que se ha llevado una persona a lo largo del tiempo.
@app.get("/personas/{persona_id}/prestamos", response_model=list[PrestamoLeer])
def historial(persona_id: int, sesion: Session = Depends(obtener_sesion)):
    return buscar(sesion, Persona, persona_id, "una persona").prestamos
