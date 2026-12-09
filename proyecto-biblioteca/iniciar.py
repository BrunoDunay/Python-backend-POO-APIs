"""Deja la biblioteca lista y levanta la API. Funciona en Windows, macOS y Linux.

Uso:
    python iniciar.py               crea la base si falta, migra, siembra si está vacía y levanta la API
    python iniciar.py --desde-cero  borra y vuelve a crear la base de desarrollo (pide confirmación)
"""

import argparse
import shutil
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
BACKEND = RAIZ / "backend"
ENV = RAIZ / ".env"
ENV_EJEMPLO = RAIZ / ".env.example"
ANFITRION = "127.0.0.1"
PUERTO = 8000


def preparar_env() -> None:
    if ENV.exists():
        return
    shutil.copy(ENV_EJEMPLO, ENV)
    print(f"No había .env: lo copié de .env.example en {ENV}")
    print("Revísalo (contraseña de PostgreSQL y CLAVE_SECRETA) y vuelve a correr: python iniciar.py")
    sys.exit(1)


def confirmar_desde_cero(nombre_de_la_base: str) -> bool:
    respuesta = input(
        f"Esto BORRA la base '{nombre_de_la_base}' con todos sus datos. Escribe 'si' para continuar: "
    )
    return respuesta.strip().lower() in {"si", "sí"}


def main() -> None:
    parser = argparse.ArgumentParser(description="Prepara y levanta la API de la biblioteca.")
    parser.add_argument("--desde-cero", action="store_true", help="borra y vuelve a crear la base de desarrollo")
    argumentos = parser.parse_args()

    preparar_env()
    sys.path.insert(0, str(BACKEND))

    # Se importan después de revisar el .env, porque app.config lo lee al importarse.
    import uvicorn
    from sqlalchemy.engine import make_url

    from app.basedatos import Sesion, borrar_base, crear_base_si_no_existe
    from app.config import configuracion
    from app.migraciones import aplicar_migraciones
    from semilla import sembrar

    url = configuracion.url_base_de_datos
    nombre = make_url(url).database

    if argumentos.desde_cero:
        if not confirmar_desde_cero(nombre):
            print("Cancelado. No se borró nada.")
            return
        borrar_base(url)
        print(f"Base '{nombre}' borrada.")

    if crear_base_si_no_existe(url):
        print(f"Base '{nombre}' creada.")
    aplicar_migraciones(url)
    print("Migraciones aplicadas (alembic upgrade head).")
    with Sesion() as sesion:
        sembrar(sesion)

    print()
    print(f"API:            http://{ANFITRION}:{PUERTO}")
    print(f"Documentación:  http://{ANFITRION}:{PUERTO}/docs")
    print(f"Salud:          http://{ANFITRION}:{PUERTO}/salud")
    print("Apágala con Ctrl+C.")
    print()
    uvicorn.run("app.api:app", host=ANFITRION, port=PUERTO, app_dir=str(BACKEND))


if __name__ == "__main__":
    main()
