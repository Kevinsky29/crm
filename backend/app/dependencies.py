# backend/app/dependencies.py
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.database import get_db
from app import crud
from app.auth_utils import decode_token

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    """
    Lee el token, valida el JWT y regresa el usuario de la base de datos.
    """
    try:
        payload = decode_token(token)
        user_id = int(payload.get("sub"))
    except Exception:
        raise HTTPException(status_code=401, detail="Token inválido o expirado")

    user = crud.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=401, detail="Usuario no encontrado")

    return user


def require_roles(roles: list[str]):
    """
    Middleware para proteger rutas por rol.
    Uso: Depends(require_roles(["admin", "supervisor"]))
    """
    def role_checker(current_user=Depends(get_current_user)):
        if current_user.rol.value not in roles:
            raise HTTPException(
                status_code=403,
                detail=f"Acceso denegado. Se requiere uno de estos roles: {roles}"
            )
        return current_user

    return role_checker
