from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.database import engine, Base, get_db
from app.routers import usuarios, carteras, cuentas_excel, gestiones, auth_router

# -----------------------------
#   CREAR TABLAS SI NO EXISTEN
# -----------------------------
Base.metadata.create_all(bind=engine)

# -----------------------------
#   INICIALIZAR FASTAPI
# -----------------------------
app = FastAPI(title="CRM Cobranza")

# -----------------------------
#       CONFIGURAR CORS
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # Para permitir peticiones desde React
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
#        REGISTRAR ROUTERS
# -----------------------------
app.include_router(auth_router.router, prefix="/auth", tags=["Auth"])
app.include_router(usuarios.router, prefix="/usuarios", tags=["Usuarios"])
app.include_router(carteras.router, prefix="/carteras", tags=["Carteras"])
app.include_router(cuentas_excel.router, prefix="/cuentas-excel", tags=["Cuentas Excel"])
app.include_router(gestiones.router, prefix="/gestiones", tags=["Gestiones"])

# -----------------------------
#         RUTA RAÍZ
# -----------------------------
@app.get("/")
def root():
    return {"msg": "CRM Cobranza API funcionando 🚀"}

# -----------------------------
#   ENDPOINT: TEST DE CONEXIÓN
# -----------------------------
@app.get("/test-db")
def test_db(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"status": "success", "message": "DB connection works!"}
    except Exception as e:
        return {"status": "error", "message": str(e)}
