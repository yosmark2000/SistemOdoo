from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime

from ..database import get_db
from ..core.dependencies import get_current_active_user
from ..models import Pago, Tratamiento, Usuario
from ..schemas import PagoCreate, PagoUpdate, PagoResponse

router = APIRouter(prefix="/pagos", tags=["Pagos"])

@router.get("/", response_model=List[PagoResponse])
def listar_pagos(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1),
    paciente_id: Optional[int] = None,
    fecha_desde: Optional[str] = None,
    fecha_hasta: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    query = db.query(Pago)
    if paciente_id:
        query = query.filter(Pago.id_paciente == paciente_id)
    
    return query.order_by(Pago.fecha_pago.desc()).offset(skip).limit(limit).all()

@router.post("/", response_model=PagoResponse, status_code=201)
def registrar_pago(
    pago_data: PagoCreate,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    tratamiento = db.query(Tratamiento).filter(Tratamiento.id_tratamiento == pago_data.id_tratamiento).first()
    if not tratamiento:
        raise HTTPException(status_code=404, detail="Tratamiento no encontrado")
    
    pago = Pago(
        **pago_data.model_dump(),
        id_paciente=tratamiento.id_paciente
    )
    db.add(pago)
    db.commit()
    db.refresh(pago)
    return pago

@router.get("/{pago_id}", response_model=PagoResponse)
def obtener_pago(
    pago_id: int,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    pago = db.query(Pago).filter(Pago.id_pago == pago_id).first()
    if not pago:
        raise HTTPException(status_code=404, detail="Pago no encontrado")
    return pago