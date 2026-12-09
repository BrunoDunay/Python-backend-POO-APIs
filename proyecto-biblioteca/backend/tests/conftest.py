"""Prepara la base de pruebas antes de correr la suite.

Las pruebas nunca tocan la base de desarrollo: usan URL_BASE_DE_PRUEBAS.
En cada corrida la base se crea si no existe, se baja a cero con
alembic downgrade base, se sube con alembic upgrade head y se siembra.
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.orm import sessionmaker

from app.api import app
from app.basedatos import crear_base_si_no_existe, obtener_sesion
from app.config import configuracion
from app.migraciones import aplicar_migraciones, revertir_migraciones
from semilla import sembrar_bibliotecaria, sembrar_catalogo

URL_DE_PRUEBAS = configuracion.url_base_de_pruebas


@pytest.fixture(scope="session")
def fabrica_de_sesiones():
    if make_url(URL_DE_PRUEBAS).database == make_url(configuracion.url_base_de_datos).database:
        pytest.exit("URL_BASE_DE_PRUEBAS apunta a la base de desarrollo; usa otra base.", returncode=1)

    crear_base_si_no_existe(URL_DE_PRUEBAS)
    revertir_migraciones(URL_DE_PRUEBAS)
    aplicar_migraciones(URL_DE_PRUEBAS)

    motor = create_engine(URL_DE_PRUEBAS)
    SesionDePruebas = sessionmaker(bind=motor)
    with SesionDePruebas() as sesion:
        sembrar_catalogo(sesion)
        sembrar_bibliotecaria(sesion)
    yield SesionDePruebas
    motor.dispose()


@pytest.fixture(scope="session")
def cliente(fabrica_de_sesiones):
    def sesion_de_pruebas():
        sesion = fabrica_de_sesiones()
        try:
            yield sesion
        finally:
            sesion.close()

    app.dependency_overrides[obtener_sesion] = sesion_de_pruebas
    with TestClient(app) as cliente_de_pruebas:
        yield cliente_de_pruebas
    app.dependency_overrides.clear()


@pytest.fixture
def encabezados_con_token(cliente):
    respuesta = cliente.post(
        "/login",
        data={
            "username": configuracion.correo_bibliotecaria,
            "password": configuracion.contrasena_bibliotecaria,
        },
    )
    token = respuesta.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
