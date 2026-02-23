from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/api/pacientes", tags=["pacientes"])

@router.get("/", response_model=List[schemas.PacienteResponse])
def listar_pacientes(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    pacientes = db.query(models.Paciente).offset(skip).limit(limit).all()
    return pacientes

@router.get("/{paciente_id}", response_model=schemas.PacienteResponse)
def obtener_paciente(
    paciente_id: int,
    db: Session = Depends(get_db)
):
    paciente = db.query(models.Paciente).filter(models.Paciente.id == paciente_id).first()
    if not paciente:
        raise HTTPException(status_code=404, detail="Paciente no encontrado")
    return paciente