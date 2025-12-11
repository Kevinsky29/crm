from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, crud
from io import BytesIO
from fastapi.responses import StreamingResponse
from app.auth import get_current_user, require_role
import pandas as pd

router = APIRouter()

# ---------- SUBIDA MASIVA ----------
@router.post("/upload/{cartera_id}")
def upload_cuentas(
    cartera_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    user = Depends(require_role("supervisor"))  # SOLO supervisores pueden subir
):
    cartera = crud.get_cartera(db, cartera_id)
    if not cartera:
        raise HTTPException(status_code=404, detail="Cartera no encontrada")

    df = pd.read_excel(file.file)
    creadas = 0
    errores = []

    for idx, row in df.iterrows():
        try:
            data_cuenta = {
                "numero_de_cuenta": row["numero_de_cuenta"],
                "nombre_cliente": row["nombre_cliente"],
                "saldo": row.get("saldo", 0),
                "cartera_id": cartera_id,
                "estatus_id": None
            }
            cuenta = crud.create_cuenta(db, data_cuenta)
            creadas += 1

            # Guardar campos personalizados
            for campo in cartera.campos:
                if campo.nombre in row:
                    valor = row[campo.nombre]
                    crud.create_cuenta_campo(db, cuenta.id, campo.id, str(valor))

        except Exception as e:
            errores.append({"fila": idx+2, "error": str(e)})

    return {"cuentas_creadas": creadas, "errores": errores}


# ---------- DESCARGA MASIVA ----------
@router.get("/download/{cartera_id}")
def download_cuentas(
    cartera_id: int,
    db: Session = Depends(get_db),
    user = Depends(get_current_user)  # todos los roles pueden descargar sus cuentas
):
    cartera = crud.get_cartera(db, cartera_id)
    if not cartera:
        raise HTTPException(status_code=404, detail="Cartera no encontrada")

    cuentas = crud.get_cuentas(db)
    cuentas = [c for c in cuentas if c.cartera_id == cartera_id]

    data = []
    for c in cuentas:
        row = {
            "numero_de_cuenta": c.numero_de_cuenta,
            "nombre_cliente": c.nombre_cliente,
            "saldo": c.saldo,
            "estatus": c.estatus.nombre if c.estatus else None
        }
        for campo in cartera.campos:
            valor_obj = next((v for v in c.valores_campos if v.campo_id == campo.id), None)
            row[campo.nombre] = valor_obj.valor if valor_obj else None
        data.append(row)

    df = pd.DataFrame(data)
    stream = BytesIO()
    df.to_excel(stream, index=False)
    stream.seek(0)

    return StreamingResponse(stream,
                             media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                             headers={"Content-Disposition": f"attachment; filename=cuentas_cartera_{cartera_id}.xlsx"})
