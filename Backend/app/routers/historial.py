from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from ..database import get_db
from ..core.dependencies import get_current_active_user
from ..models import HistoriaClinica, Odontograma, Paciente, Usuario
from ..schemas import (
    HistoriaClinicaCreate, HistoriaClinicaUpdate, HistoriaClinicaResponse,
    OdontogramaCreate, OdontogramaResponse
)

router = APIRouter(prefix="/historias", tags=["Historias Clínicas"])

@router.get("/paciente/{paciente_id}", response_model=HistoriaClinicaResponse)
def get_historia_by_paciente(
    paciente_id: int,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    historia = db.query(HistoriaClinica).filter(HistoriaClinica.id_paciente == paciente_id).first()
    if not historia:
        raise HTTPException(status_code=404, detail="Historia clínica no encontrada")
    return historia

@router.put("/{historia_id}", response_model=HistoriaClinicaResponse)
def actualizar_historia(
    historia_id: int,
    historia_data: HistoriaClinicaUpdate,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    historia = db.query(HistoriaClinica).filter(HistoriaClinica.id_historia == historia_id).first()
    if not historia:
        raise HTTPException(status_code=404, detail="Historia clínica no encontrada")
    
    update_data = historia_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(historia, field, value)
    
    db.commit()
    db.refresh(historia)
    return historia

@router.post("/odontograma", response_model=OdontogramaResponse, status_code=201)
def crear_odontograma(
    odontograma_data: OdontogramaCreate,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    odontograma = Odontograma(**odontograma_data.model_dump())
    db.add(odontograma)
    db.commit()
    db.refresh(odontograma)
    return odontograma

@router.get("/odontograma/historia/{historia_id}", response_model=List[OdontogramaResponse])
def listar_odontogramas(
    historia_id: int,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    return db.query(Odontograma).filter(Odontograma.id_historia == historia_id).all()