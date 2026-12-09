from pathlib import Path

from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.security import OAuth2PasswordRequestForm
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session

from app.basedatos import obtener_sesion
from app.catalogo import Catalogo
from app.esquemas import (
    AutorLeer,
    EditorialLeer,
    LibroActualizar,
    LibroCrear,
    LibroLeer,
    Token,
)
from app.excepciones import LibroNoEncontradoError
from app.modelos import Autor, Bibliotecario, Editorial, Libro
from app.seguridad import bibliotecario_actual, crear_token, verificar_contrasena

app = FastAPI(title="Biblioteca Inadaptados API", version="0.2.0")


def buscar_libro(libro_id: int, sesion: Session) -> Libro:
    try:
        return Catalogo(sesion).buscar(libro_id)
    except LibroNoEncontradoError as error:
        raise HTTPException(status_code=404, detail=str(error))


def revisar_referencias(autor_id: int | None, editorial_id: int | None, sesion: Session) -> None:
    if autor_id is not None and sesion.get(Autor, autor_id) is None:
        raise HTTPException(status_code=400, detail=f"No existe un autor con id {autor_id}")
    if editorial_id is not None and sesion.get(Editorial, editorial_id) is None:
        raise HTTPException(status_code=400, detail=f"No existe una editorial con id {editorial_id}")


@app.get("/salud")
def salud():
    return {"estado": "ok", "servicio": "Biblioteca Inadaptados"}


@app.post("/login", response_model=Token)
def iniciar_sesion(
    formulario: OAuth2PasswordRequestForm = Depends(),
    sesion: Session = Depends(obtener_sesion),
):
    # OAuth2 obliga a que los campos se llamen username y password; username es el correo.
    bibliotecario = sesion.query(Bibliotecario).filter_by(correo=formulario.username).first()
    if bibliotecario is None or not verificar_contrasena(formulario.password, bibliotecario.contrasena_hash):
        raise HTTPException(status_code=401, detail="Correo o contraseña incorrectos.")
    return Token(access_token=crear_token(bibliotecario.correo), token_type="bearer")


@app.get("/autores", response_model=list[AutorLeer])
def listar_autores(sesion: Session = Depends(obtener_sesion)):
    return sesion.query(Autor).order_by(Autor.id).all()


@app.get("/editoriales", response_model=list[EditorialLeer])
def listar_editoriales(sesion: Session = Depends(obtener_sesion)):
    return sesion.query(Editorial).order_by(Editorial.id).all()


@app.get("/libros", response_model=list[LibroLeer])
def listar_libros(
    autor_id: int | None = None,
    editorial_id: int | None = None,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    sesion: Session = Depends(obtener_sesion),
):
    consulta = sesion.query(Libro).order_by(Libro.id)
    # Primero se filtra y después se recorta la tanda.
    if autor_id is not None:
        consulta = consulta.filter_by(autor_id=autor_id)
    if editorial_id is not None:
        consulta = consulta.filter_by(editorial_id=editorial_id)
    return consulta.offset(skip).limit(limit).all()


@app.get("/libros/{libro_id}", response_model=LibroLeer)
def obtener_libro(libro_id: int, sesion: Session = Depends(obtener_sesion)):
    return buscar_libro(libro_id, sesion)


@app.post("/libros", response_model=LibroLeer, status_code=201)
def crear_libro(
    datos: LibroCrear,
    sesion: Session = Depends(obtener_sesion),
    _bibliotecario: Bibliotecario = Depends(bibliotecario_actual),
):
    revisar_referencias(datos.autor_id, datos.editorial_id, sesion)
    return Catalogo(sesion).agregar_libro(**datos.model_dump())


@app.put("/libros/{libro_id}", response_model=LibroLeer)
def actualizar_libro(
    libro_id: int,
    datos: LibroActualizar,
    sesion: Session = Depends(obtener_sesion),
    _bibliotecario: Bibliotecario = Depends(bibliotecario_actual),
):
    libro = buscar_libro(libro_id, sesion)
    cambios = datos.model_dump(exclude_unset=True, exclude_none=True)
    revisar_referencias(cambios.get("autor_id"), cambios.get("editorial_id"), sesion)
    for campo, valor in cambios.items():
        setattr(libro, campo, valor)
    sesion.commit()
    return libro


@app.delete("/libros/{libro_id}", status_code=204)
def eliminar_libro(
    libro_id: int,
    sesion: Session = Depends(obtener_sesion),
    _bibliotecario: Bibliotecario = Depends(bibliotecario_actual),
):
    libro = buscar_libro(libro_id, sesion)
    if libro.prestamos:
        raise HTTPException(
            status_code=409,
            detail=f"No se puede dar de baja «{libro.nombre}» porque tiene {len(libro.prestamos)} préstamo(s) registrados.",
        )
    sesion.delete(libro)
    sesion.commit()
    return None


# El front (HTML, CSS y JS sin build) se monta al final, después de todas las rutas de
# la API: así /libros, /login, /autores y /editoriales siguen contestando JSON y solo lo
# que no es de la API cae aquí. html=True sirve index.html en /.
CARPETA_WEB = Path(__file__).resolve().parent / "web"
app.mount("/", StaticFiles(directory=CARPETA_WEB, html=True), name="web")
