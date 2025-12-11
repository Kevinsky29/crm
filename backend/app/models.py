from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime, Float, Enum
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime
import enum
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# -------------------------------------------------------------------
#                           ROLES
# -------------------------------------------------------------------
class RolEnum(str, enum.Enum):
    admin = "admin"
    supervisor = "supervisor"
    analista = "analista"


# -------------------------------------------------------------------
#                           USUARIOS
# -------------------------------------------------------------------
class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    nombre = Column(String, nullable=False)
    rol = Column(Enum(RolEnum), nullable=False)
    activo = Column(Boolean, default=True)

    carteras = relationship("Cartera", back_populates="supervisor")
    gestiones = relationship("Gestion", back_populates="analista")

    def set_password(self, password: str):
        self.hashed_password = pwd_context.hash(password)

    def verify_password(self, password: str):
        return pwd_context.verify(password, self.hashed_password)


# -------------------------------------------------------------------
#                           CARTERAS
# -------------------------------------------------------------------
class Cartera(Base):
    __tablename__ = "carteras"

    id = Column(Integer, primary_key=True)
    nombre = Column(String, nullable=False)
    supervisor_id = Column(Integer, ForeignKey("usuarios.id"))
    activa = Column(Boolean, default=True)

    supervisor = relationship("Usuario", back_populates="carteras")
    cuentas = relationship("Cuenta", back_populates="cartera")
    campos = relationship("CampoPersonalizado", back_populates="cartera")
    estatus = relationship("Estatus", back_populates="cartera")


# -------------------------------------------------------------------
#                           CUENTAS
# -------------------------------------------------------------------
class Cuenta(Base):
    __tablename__ = "cuentas"

    id = Column(Integer, primary_key=True)
    numero_de_cuenta = Column(String, nullable=False)
    nombre_cliente = Column(String, nullable=False)
    saldo = Column(Float, default=0)
    cartera_id = Column(Integer, ForeignKey("carteras.id"))
    estatus_id = Column(Integer, ForeignKey("estatus.id"))

    cartera = relationship("Cartera", back_populates="cuentas")
    estatus = relationship("Estatus", back_populates="cuentas")
    gestiones = relationship("Gestion", back_populates="cuenta")
    valores_campos = relationship("ValorCampo", back_populates="cuenta")


# -------------------------------------------------------------------
#                CAMPOS PERSONALIZADOS por CARTERA
# -------------------------------------------------------------------
class CampoPersonalizado(Base):
    __tablename__ = "campos_personalizados"

    id = Column(Integer, primary_key=True)
    nombre = Column(String, nullable=False)
    tipo = Column(String, default="string")
    cartera_id = Column(Integer, ForeignKey("carteras.id"))

    cartera = relationship("Cartera", back_populates="campos")
    valores = relationship("ValorCampo", back_populates="campo")


class ValorCampo(Base):
    __tablename__ = "valores_campos"

    id = Column(Integer, primary_key=True)
    cuenta_id = Column(Integer, ForeignKey("cuentas.id"))
    campo_id = Column(Integer, ForeignKey("campos_personalizados.id"))
    valor = Column(String, nullable=True)

    cuenta = relationship("Cuenta", back_populates="valores_campos")
    campo = relationship("CampoPersonalizado", back_populates="valores")


# -------------------------------------------------------------------
#                            ESTATUS
# -------------------------------------------------------------------
class Estatus(Base):
    __tablename__ = "estatus"

    id = Column(Integer, primary_key=True)
    nombre = Column(String, nullable=False)
    cartera_id = Column(Integer, ForeignKey("carteras.id"))

    cartera = relationship("Cartera", back_populates="estatus")
    cuentas = relationship("Cuenta", back_populates="estatus")


# -------------------------------------------------------------------
#                            GESTIONES
# -------------------------------------------------------------------
class Gestion(Base):
    __tablename__ = "gestiones"

    id = Column(Integer, primary_key=True)
    cuenta_id = Column(Integer, ForeignKey("cuentas.id"), nullable=False)
    analista_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    comentario = Column(String, nullable=False)
    fecha = Column(DateTime, default=datetime.utcnow)

    cuenta = relationship("Cuenta", back_populates="gestiones")
    analista = relationship("Usuario", back_populates="gestiones")
