from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from ..database import get_db
from ..core.dependencies import get_current_active_user
from ..models import Servicio, Usuario
from ..schemas import ServicioCreate, ServicioUpdate, ServicioResponse

router = APIRouter(prefix="/servicios", tags=["Servicios"])

@router.get("/", response_model=List[ServicioResponse])
def listar_servicios(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1),
    categoria: Optional[str] = None,
    activo: Optional[bool] = None,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    query = db.query(Servicio)
    if categoria:
        query = query.filter(Servicio.categoria == categoria)
    if activo is not None:
        query = query.filter(Servicio.activo == activo)
    
    return query.offset(skip).limit(limit).all()

@router.get("/{servicio_id}", response_model=ServicioResponse)
def obtener_servicio(
    servicio_id: int,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    servicio = db.query(Servicio).filter(Servicio.id_servicio == servicio_id).first()
    if not servicio:
        raise HTTPException(status_code=404, detail="Servicio no encontrado")
    return servicio

@router.post("/", response_model=ServicioResponse, status_code=201)
def crear_servicio(
    servicio_data: ServicioCreate,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    existente = db.query(Servicio).filter(Servicio.codigo_servicio == servicio_data.codigo_servicio).first()
    if existente:
        raise HTTPException(status_code=400, detail="Código de servicio ya existe")
    
    servicio = Servicio(**servicio_data.model_dump())
    db.add(servicio)
    db.commit()
    db.refresh(servicio)
    return servicio

@router.put("/{servicio_id}", response_model=ServicioResponse)
def actualizar_servicio(
    servicio_id: int,
    servicio_data: ServicioUpdate,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    servicio = db.query(Servicio).filter(Servicio.id_servicio == servicio_id).first()
    if not servicio:
        raise HTTPException(status_code=404, detail="Servicio no encontrado")
    
    update_data = servicio_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(servicio, field, value)
    
    db.commit()
    db.refresh(servicio)
    return servicio

@router.delete("/{servicio_id}", status_code=204)
def eliminar_servicio(
    servicio_id: int,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    servicio = db.query(Servicio).filter(Servicio.id_servicio == servicio_id).first()
    if not servicio:
        raise HTTPException(status_code=404, detail="Servicio no encontrado")
    
    servicio.activo = False
    db.commit()
    return None