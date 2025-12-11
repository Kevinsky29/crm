from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app import crud, schemas
from app.auth import require_role, get_current_user

router = APIRouter()

# Crear una nueva cartera (solo admin)
@router.post("/", response_model=schemas.CarteraOut)
def crear_cartera(cartera: schemas.CarteraCreate,
                  db: Session = Depends(get_db),
                  user = Depends(require_role("admin"))):
    return crud.create_cartera(db, cartera)

# Listar todas las carteras (cualquier usuario)
@router.get("/", response_model=list[schemas.CarteraOut])
def listar_carteras(db: Session = Depends(get_db),
                    user = Depends(get_current_user)):
    return db.query(crud.models.Cartera).all()
