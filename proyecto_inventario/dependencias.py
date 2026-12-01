import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from core.config import settings
from core.database import obtener_bd
from core.security import ALGORITMO
from models.usuario import Usuario as UsuarioModel

# Le indica a swagger cual es la URL desde la que se obtiene el token
oauth2_scheme= OAuth2PasswordBearer(tokenURL="/auth/login")

async def obtener_usuario_actual(
        token: str = Depends(oauth2_scheme),
        db: AsyncSession = Depends(obtener_bd)
) -> UsuarioModel:
    exception_credenciales = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Token Invalido o expirado",
        headers={"WWW-Authenticate": "Bearer"}
    )
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[ALGORITMO])
        email: str = payload.get("sub")
        if email is None:
            raise exception_credenciales
    except jwt.PyJWTError:
        raise exception_credenciales

    resultado = await db.execute(select(UsuarioModel).where(UsuarioModel.email == email))
    usuario = resultado.scalar_one_or_none

    if usuario is None or not usuario.activo:
        raise exception_credenciales
    return usuario

async def requerir_gerente(usuario_actual: UsuarioModel = Depends(obtener_usuario_actual)):
    if usuario_actual.rol != "gerente":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Acceso denegado: No eres gerente."
        )

    return usuario_actual