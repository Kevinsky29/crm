from sqlalchemy.orm import Session
from app import models, schemas
from typing import List, Optional


# ---------------------------------------------------------
#                        USUARIOS
# ---------------------------------------------------------
def get_usuario_by_username(db: Session, username: str):
    return db.query(models.Usuario).filter(models.Usuario.username == username).first()


def get_usuario(db: Session, usuario_id: int):
    return db.query(models.Usuario).filter(models.Usuario.id == usuario_id).first()


def create_usuario(db: Session, usuario: schemas.UsuarioCreate):
    db_usuario = models.Usuario(
        username=usuario.username,
        nombre=usuario.nombre,
        rol=usuario.rol,
        activo=True,
    )
    db_usuario.set_password(usuario.password)
    db.add(db_usuario)
    db.commit()
    db.refresh(db_usuario)
    return db_usuario


def update_usuario(db: Session, usuario_id: int, data: schemas.UsuarioUpdate):
    usuario = get_usuario(db, usuario_id)
    if not usuario:
        return None

    for field, value in data.dict(exclude_unset=True).items():
        setattr(usuario, field, value)

    db.commit()
    db.refresh(usuario)
    return usuario


def get_usuarios(db: Session):
    return db.query(models.Usuario).all()


# ---------------------------------------------------------
#                        CARTERAS
# ---------------------------------------------------------
def get_carteras(db: Session):
    return db.query(models.Cartera).all()


def get_cartera(db: Session, cartera_id: int):
    return db.query(models.Cartera).filter(models.Cartera.id == cartera_id).first()


def create_cartera(db: Session, cartera: schemas.CarteraCreate):
    db_cartera = models.Cartera(
        nombre=cartera.nombre,
        supervisor_id=cartera.supervisor_id,
        activa=True,
    )
    db.add(db_cartera)
    db.commit()
    db.refresh(db_cartera)
    return db_cartera


# ---------------------------------------------------------
#                      ESTATUS
# ---------------------------------------------------------
def create_estatus(db: Session, cartera_id: int, nombre: str):
    db_estatus = models.Estatus(
        nombre=nombre,
        cartera_id=cartera_id,
    )
    db.add(db_estatus)
    db.commit()
    db.refresh(db_estatus)
    return db_estatus


def get_estatus_by_cartera(db: Session, cartera_id: int):
    return db.query(models.Estatus).filter(models.Estatus.cartera_id == cartera_id).all()


# ---------------------------------------------------------
#                   CAMPOS PERSONALIZADOS
# ---------------------------------------------------------
def create_campo_personalizado(db: Session, cartera_id: int, campo: schemas.CampoPersonalizadoBase):
    new_campo = models.CampoPersonalizado(
        nombre=campo.nombre,
        tipo=campo.tipo,
        cartera_id=cartera_id,
    )
    db.add(new_campo)
    db.commit()
    db.refresh(new_campo)
    return new_campo


def get_campos_de_cartera(db: Session, cartera_id: int):
    return db.query(models.CampoPersonalizado).filter(models.CampoPersonalizado.cartera_id == cartera_id).all()


# ---------------------------------------------------------
#                          CUENTAS
# ---------------------------------------------------------
def create_cuenta(db: Session, cuenta: schemas.CuentaCreate):
    nueva_cuenta = models.Cuenta(
        numero_de_cuenta=cuenta.numero_de_cuenta,
        nombre_cliente=cuenta.nombre_cliente,
        saldo=cuenta.saldo,
        cartera_id=cuenta.cartera_id,
        estatus_id=cuenta.estatus_id
    )
    db.add(nueva_cuenta)
    db.commit()
    db.refresh(nueva_cuenta)
    return nueva_cuenta


def get_cuentas_by_cartera(db: Session, cartera_id: int):
    return db.query(models.Cuenta).filter(models.Cuenta.cartera_id == cartera_id).all()


# ---------------------------------------------------------
#                         GESTIONES
# ---------------------------------------------------------
def create_gestion(db: Session, gestion: schemas.GestionCreate):
    nueva = models.Gestion(
        cuenta_id=gestion.cuenta_id,
        analista_id=gestion.analista_id,
        comentario=gestion.comentario,
    )
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva


def get_gestiones_de_cuenta(db: Session, cuenta_id: int):
    return db.query(models.Gestion).filter(models.Gestion.cuenta_id == cuenta_id).all()
