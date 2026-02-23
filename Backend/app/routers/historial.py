from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import text

from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/api/historial", tags=["historial"])

@router.get("/paciente/{paciente_id}", response_model=List[schemas.HistorialClinicoItem])
def obtener_historial_paciente(
    paciente_id: int,
    db: Session = Depends(get_db)
):
    # Usar la vista creada en la BD
    query = text("""
        SELECT * FROM historial_clinico_completo 
        WHERE paciente_id = :paciente_id
        ORDER BY fecha_atencion DESC
    """)
    
    result = db.execute(query, {"paciente_id": paciente_id}).fetchall()
    
    # Convertir a lista de diccionarios
    historial = []
    for row in result:
        historial.append({
            "paciente_id": row[0],
            "nombre_completo_paciente": row[1],
            "tratamiento_id": row[2],
            "fecha_atencion": row[3],
            "tratamiento": row[4],
            "diagnostico": row[5],
            "monto_cobrado": row[6],
            "observaciones": row[7],
            "fecha_cita": row[8]
        })
    
    return historial