# app/create_admin.py
from app.database import SessionLocal
from app.models import Usuario
from app.auth_utils import get_password_hash

def create_admin():
    db = SessionLocal()

    username = "dasdasda"
    password = "1"   # <= NO más de 72 chars
    nombre = "Administrador General"

    user = Usuario(
        username=username,
        hashed_password=get_password_hash(password),
        nombre=nombre,
        rol="admin"
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    print("Administrador creado:", user.username)

if __name__ == "__main__":
    create_admin()
