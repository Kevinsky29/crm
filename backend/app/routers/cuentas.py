from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app import crud, schemas

router = APIRouter()

@router.post("/", response_model=schemas.CuentaOut)
def crear_cuenta(data: schemas.CuentaCreate, db: Session = Depends(get_db)):
    return crud.create_cuenta(db, data)

@router.get("/", response_model=list[schemas.CuentaOut])
def listar_cuentas(skip: int = 0, limit: int = 50, db: Session = Depends(get_db)):
    return crud.get_cuentas(db, skip=skip, limit=limit)

@router.put("/{cuenta_id}", response_model=schemas.CuentaOut)
def editar_cuenta(cuenta_id: int, data: schemas.CuentaCreate, db: Session = Depends(get_db)):
    cuenta = crud.update_cuenta(db, cuenta_id, data)
    if not cuenta:
        raise HTTPException(status_code=404, detail="Cuenta no encontrada")
    return cuenta

@router.delete("/{cuenta_id}")
def eliminar_cuenta(cuenta_id: int, db: Session = Depends(get_db)):
    result = crud.delete_cuenta(db, cuenta_id)
    if not result:
        raise HTTPException(status_code=404, detail="Cuenta no encontrada")
    return {"detail": "Cuenta eliminada"}

