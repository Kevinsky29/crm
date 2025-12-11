from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.database import get_db
from app import crud, schemas
from app.auth_utils import verify_password, create_access_token
from app.dependencies import get_current_user

router = APIRouter()


@router.post("/register", response_model=schemas.UsuarioOut, status_code=201)
def register_user(user: schemas.UsuarioCreate, db: Session = Depends(get_db)):
    existing = crud.get_user_by_username(db, user.username)
    if existing:
        raise HTTPException(status_code=400, detail="El usuario ya existe")
    created = crud.create_user(db, user)
    return created


@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    db_user = crud.get_user_by_username(db, form_data.username)
    if not db_user or not verify_password(form_data.password, db_user.hashed_password):
        raise HTTPException(status_code=400, detail="Usuario o contraseña incorrectos")

    token = create_access_token({"sub": str(db_user.id), "rol": db_user.rol.value})
    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "id": db_user.id,
            "username": db_user.username,
            "nombre": db_user.nombre,
            "rol": db_user.rol.value
        }
    }


@router.get("/me", response_model=schemas.UsuarioOut)
def me(current_user = Depends(get_current_user)):
    return current_user
