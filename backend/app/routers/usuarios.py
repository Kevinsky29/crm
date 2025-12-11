# backend/app/routers/usuarios.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import crud
from app.schemas import UsuarioCreate, UsuarioOut, UsuarioUpdate
from app.dependencies import get_current_user, require_roles

router = APIRouter()


# -------------------------------------------------------
#   LISTAR TODOS LOS USUARIOS (solo admin/supervisor)
# -------------------------------------------------------
@router.get("/", response_model=list[UsuarioOut])
def listar_usuarios(
    db: Session = Depends(get_db),
    _: dict = Depends(require_roles(["admin", "supervisor"]))
):
    return crud.get_usuarios(db)


# -------------------------------------------------------
#   OBTENER USUARIO POR ID (admin/supervisor)
# -------------------------------------------------------
@router.get("/{usuario_id}", response_model=UsuarioOut)
def obtener_usuario(
    usuario_id: int,
    db: Session = Depends(get_db),
    _: dict = Depends(require_roles(["admin", "supervisor"]))
):
    user = crud.get_user_by_id(db, usuario_id)
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return user


# -------------------------------------------------------
#   CREAR USUARIO (solo admin)
# -------------------------------------------------------
@router.post("/", response_model=UsuarioOut)
def crear_usuario(
    usuario: UsuarioCreate,
    db: Session = Depends(get_db),
    _: dict = Depends(require_roles(["admin"]))
):
    existe = crud.get_user_by_username(db, usuario.username)
    if existe:
        raise HTTPException(status_code=400, detail="Ya existe un usuario con ese username")

    nuevo = crud.create_user(db, usuario)
    return nuevo


# -------------------------------------------------------
#   ACTUALIZAR USUARIO (admin o el mismo usuario)
# -------------------------------------------------------
@router.put("/{usuario_id}", response_model=UsuarioOut)
def actualizar_usuario(
    usuario_id: int,
    usuario_update: UsuarioUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    user = crud.get_user_by_id(db, usuario_id)
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    # Solo admin o dueño de la cuenta puede actualizar
    if current_user.rol.value != "admin" and current_user.id != usuario_id:
        raise HTTPException(status_code=403, detail="No tienes permisos para actualizar este usuario")

    user = crud.update_user(db, usuario_id, usuario_update)
    return user


# -------------------------------------------------------
#   BORRAR USUARIO (solo admin)
# -------------------------------------------------------
@router.delete("/{usuario_id}")
def borrar_usuario(
    usuario_id: int,
    db: Session = Depends(get_db),
    _: dict = Depends(require_roles(["admin"]))
):
    eliminado = crud.delete_user(db, usuario_id)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    return {"msg": "Usuario eliminado correctamente"}
