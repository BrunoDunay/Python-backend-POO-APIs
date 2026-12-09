from app.config import configuracion
from app.seguridad import hashear, verificar_contrasena


# --- Contraseñas y login ---

def test_la_contrasena_correcta_verifica_y_la_incorrecta_no():
    hash_guardado = hashear("contrasena-de-prueba")
    assert verificar_contrasena("contrasena-de-prueba", hash_guardado)
    assert not verificar_contrasena("otra-contrasena", hash_guardado)


def test_login_con_correo_y_contrasena_correctos_responde_200_con_token(cliente):
    respuesta = cliente.post(
        "/login",
        data={
            "username": configuracion.correo_bibliotecaria,
            "password": configuracion.contrasena_bibliotecaria,
        },
    )
    assert respuesta.status_code == 200
    cuerpo = respuesta.json()
    assert cuerpo["token_type"] == "bearer"
    assert cuerpo["access_token"]


def test_login_con_contrasena_incorrecta_responde_401(cliente):
    respuesta = cliente.post(
        "/login",
        data={"username": configuracion.correo_bibliotecaria, "password": "no-es-la-contrasena"},
    )
    assert respuesta.status_code == 401


# --- Escrituras con y sin gafete ---

def test_crear_libro_con_token_responde_201(cliente, encabezados_con_token):
    respuesta = cliente.post(
        "/libros",
        json={"nombre": "Balún Canán", "autor_id": 1, "editorial_id": 1},
        headers=encabezados_con_token,
    )
    assert respuesta.status_code == 201
    assert respuesta.json()["nombre"] == "Balún Canán"


def test_crear_libro_sin_token_responde_401(cliente):
    respuesta = cliente.post(
        "/libros", json={"nombre": "Sin gafete", "autor_id": 1, "editorial_id": 1}
    )
    assert respuesta.status_code == 401


def test_crear_libro_con_nombre_vacio_y_token_responde_422(cliente, encabezados_con_token):
    respuesta = cliente.post(
        "/libros",
        json={"nombre": "   ", "autor_id": 1, "editorial_id": 1},
        headers=encabezados_con_token,
    )
    assert respuesta.status_code == 422


def test_crear_libro_con_autor_que_no_existe_responde_400(cliente, encabezados_con_token):
    respuesta = cliente.post(
        "/libros",
        json={"nombre": "Autor fantasma", "autor_id": 999999, "editorial_id": 1},
        headers=encabezados_con_token,
    )
    assert respuesta.status_code == 400


def test_dar_de_baja_un_libro_con_prestamos_responde_409(cliente, encabezados_con_token):
    # Pedro Páramo (id 1) tiene préstamos en la semilla.
    respuesta = cliente.delete("/libros/1", headers=encabezados_con_token)
    assert respuesta.status_code == 409


# --- Lecturas abiertas ---

def test_el_libro_999999_no_existe_y_responde_404(cliente):
    respuesta = cliente.get("/libros/999999")
    assert respuesta.status_code == 404


def test_las_tandas_con_skip_0_y_limit_2_traen_exactamente_2_libros(cliente):
    respuesta = cliente.get("/libros", params={"skip": 0, "limit": 2})
    assert respuesta.status_code == 200
    assert len(respuesta.json()) == 2


def test_las_tandas_con_skip_50_traen_lista_vacia_con_200(cliente):
    respuesta = cliente.get("/libros", params={"skip": 50})
    assert respuesta.status_code == 200
    assert respuesta.json() == []


def test_get_autores_devuelve_los_autores_ordenados_por_id(cliente):
    respuesta = cliente.get("/autores")
    assert respuesta.status_code == 200
    ids = [autor["id"] for autor in respuesta.json()]
    assert ids and ids == sorted(ids)


def test_get_editoriales_devuelve_las_editoriales_ordenadas_por_id(cliente):
    respuesta = cliente.get("/editoriales")
    assert respuesta.status_code == 200
    ids = [editorial["id"] for editorial in respuesta.json()]
    assert ids and ids == sorted(ids)


def test_get_salud_responde_200(cliente):
    respuesta = cliente.get("/salud")
    assert respuesta.status_code == 200
    assert respuesta.json()["estado"] == "ok"


def test_la_semilla_deja_los_tres_libros_en_orden_por_id(cliente):
    respuesta = cliente.get("/libros", params={"limit": 3})
    assert [libro["nombre"] for libro in respuesta.json()] == [
        "Pedro Páramo",
        "El llano en llamas",
        "Los recuerdos del porvenir",
    ]


def test_los_libros_traen_su_portada_y_los_que_no_tienen_traen_null(cliente):
    libros = cliente.get("/libros", params={"limit": 4}).json()
    assert libros[0]["portada"] is None  # Pedro Páramo no tiene portada
    assert libros[3]["portada"] == "/img/portadas/romper-el-circulo.jpg"
    assert cliente.get(libros[3]["portada"]).status_code == 200
