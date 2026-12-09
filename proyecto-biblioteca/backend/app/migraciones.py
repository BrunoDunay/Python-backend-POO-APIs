"""Aplica las migraciones de Alembic desde Python (lo usan iniciar.py y las pruebas)."""

from pathlib import Path

from alembic import command
from alembic.config import Config

ALEMBIC_INI = Path(__file__).resolve().parents[1] / "alembic.ini"


def _configuracion_alembic(url: str) -> Config:
    configuracion = Config(str(ALEMBIC_INI))
    configuracion.attributes["url_base_de_datos"] = url
    return configuracion


def aplicar_migraciones(url: str) -> None:
    command.upgrade(_configuracion_alembic(url), "head")


def revertir_migraciones(url: str) -> None:
    command.downgrade(_configuracion_alembic(url), "base")
