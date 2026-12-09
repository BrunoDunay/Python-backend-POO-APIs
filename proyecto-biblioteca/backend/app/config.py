from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# proyecto-biblioteca/backend/app/config.py -> proyecto-biblioteca/
RAIZ_DEL_PROYECTO = Path(__file__).resolve().parents[2]


class Configuracion(BaseSettings):
    """Lee la configuración del archivo .env de la raíz del proyecto.

    Las variables del sistema tienen prioridad sobre las del .env.
    """

    model_config = SettingsConfigDict(
        env_file=RAIZ_DEL_PROYECTO / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    url_base_de_datos: str
    url_base_de_pruebas: str
    clave_secreta: str
    minutos_vigencia: int = 30
    correo_bibliotecaria: str
    contrasena_bibliotecaria: str


configuracion = Configuracion()
