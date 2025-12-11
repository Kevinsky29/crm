from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app import crud
from pydantic import BaseModel
from app.auth import get_current_user, require_role

router = APIRouter()

class GestionCreate(BaseModel):
    cuenta_id: int
    comentario: str

class GestionOut(BaseModel):
    id: int
    cuenta_id: int
    analista_id: int
    comentario: str
    fecha: str
    class Config:
        orm_mode = True

@router.post("/", response_model=GestionOut)
def crear_gestion(data: GestionCreate, db: Session = Depends(get_db),
                  user = Depends(require_role("analista"))):  # Solo analistas
    return crud.create_gestion(db, data.cuenta_id, user.id, data.comentario)

@router.get("/{cuenta_id}", response_model=list[GestionOut])
def listar_gestiones(cuenta_id: int, db: Session = Depends(get_db),
                     user = Depends(get_current_user)):  # Todos pueden ver
    return crud.get_gestiones(db, cuenta_id)
