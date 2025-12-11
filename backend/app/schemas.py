from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List
from datetime import datetime
from enum import Enum


# ============================================================
#                       ROLES
# ============================================================

class RolEnum(str, Enum):
    admin = "admin"
    supervisor = "supervisor"
    analista = "analista"


# ============================================================
#                   USUARIOS
# ============================================================

class UsuarioBase(BaseModel):
    username: str
    nombre: str
    rol: RolEnum
    activo: bool = True

    model_config = ConfigDict(from_attributes=True)


class UsuarioCreate(BaseModel):
    username: str
    password: str
    nombre: str
    rol: RolEnum


class UsuarioUpdate(BaseModel):
    nombre: Optional[str] = None
    rol: Optional[RolEnum] = None
    activo: Optional[bool] = None


class UsuarioOut(UsuarioBase):
    id: int


# ============================================================
#                   CARTERAS
# ============================================================

class CarteraBase(BaseModel):
    nombre: str
    activa: bool = True

    model_config = ConfigDict(from_attributes=True)


class CarteraCreate(BaseModel):
    nombre: str
    supervisor_id: Optional[int] = None


class CarteraUpdate(BaseModel):
    nombre: Optional[str] = None
    activa: Optional[bool] = None
    supervisor_id: Optional[int] = None


class CarteraOut(CarteraBase):
    id: int
    supervisor_id: Optional[int]


# ============================================================
#                   CAMPOS PERSONALIZADOS
# ============================================================

class CampoPersonalizadoBase(BaseModel):
    nombre: str
    tipo: str = "string"

    model_config = ConfigDict(from_attributes=True)


class CampoPersonalizadoCreate(BaseModel):
    nombre: str
    tipo: str = "string"
    cartera_id: int


class CampoPersonalizadoOut(CampoPersonalizadoBase):
    id: int
    cartera_id: int


# ============================================================
#                   CUENTAS
# ============================================================

class CuentaBase(BaseModel):
    numero_de_cuenta: str
    nombre_cliente: str
    saldo: float = 0

    model_config = ConfigDict(from_attributes=True)


class CuentaCreate(BaseModel):
    numero_de_cuenta: str
    nombre_cliente: str
    saldo: float = 0
    cartera_id: int
    estatus_id: Optional[int] = None


class CuentaOut(CuentaBase):
    id: int
    cartera_id: int
    estatus_id: Optional[int]


# ============================================================
#                   ESTATUS
# ============================================================

class EstatusBase(BaseModel):
    nombre: str
    cartera_id: int

    model_config = ConfigDict(from_attributes=True)


class EstatusCreate(BaseModel):
    nombre: str
    cartera_id: int


class EstatusOut(EstatusBase):
    id: int


# ============================================================
#                   VALORES CAMPOS
# ============================================================

class ValorCampoBase(BaseModel):
    valor: Optional[str]

    model_config = ConfigDict(from_attributes=True)


class ValorCampoCreate(BaseModel):
    cuenta_id: int
    campo_id: int
    valor: Optional[str] = None


class ValorCampoOut(ValorCampoBase):
    id: int
    cuenta_id: int
    campo_id: int


# ============================================================
#                   GESTIONES
# ============================================================

class GestionBase(BaseModel):
    comentario: str

    model_config = ConfigDict(from_attributes=True)


class GestionCreate(BaseModel):
    cuenta_id: int
    analista_id: int
    comentario: str


class GestionOut(GestionBase):
    id: int
    cuenta_id: int
    analista_id: int
    fecha: datetime
