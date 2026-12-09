from datetime import datetime, timedelta, timezone

import bcrypt
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from sqlalchemy.orm import Session

from app.basedatos import obtener_sesion
from app.config import configuracion
from app.modelos import Bibliotecario

ALGORITMO = "HS256"

# auto_error=False para responder el 401 con un mensaje en español.
esquema_oauth2 = OAuth2PasswordBearer(tokenUrl="login", auto_error=False)


def hashear(contrasena: str) -> str:
    return bcrypt.hashpw(contrasena.encode(), bcrypt.gensalt()).decode()


def verificar_contrasena(contrasena: str, hash_guardado: str) -> bool:
    return bcrypt.checkpw(contrasena.encode(), hash_guardado.encode())


def crear_token(correo: str) -> str:
    vence = datetime.now(timezone.utc) + timedelta(minutes=configuracion.minutos_vigencia)
    return jwt.encode({"sub": correo, "exp": vence}, configuracion.clave_secreta, ALGORITMO)


def bibliotecario_actual(
    token: str | None = Depends(esquema_oauth2),
    sesion: Session = Depends(obtener_sesion),
) -> Bibliotecario:
    """El gafete: las rutas que escriben lo piden; sin token válido responde 401."""
    if token is None:
        raise HTTPException(
            status_code=401,
            detail="Falta el token: inicia sesión.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    try:
        contenido = jwt.decode(token, configuracion.clave_secreta, algorithms=[ALGORITMO])
    except JWTError:
        raise HTTPException(status_code=401, detail="Token inválido o vencido.")
    bibliotecario = sesion.query(Bibliotecario).filter_by(correo=contenido.get("sub")).first()
    if bibliotecario is None:
        raise HTTPException(status_code=401, detail="Token inválido o vencido.")
    return bibliotecario
