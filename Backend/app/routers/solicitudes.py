from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime

from ..database import get_db
from ..core.dependencies import get_current_active_user
from ..models import SolicitudCita, Paciente, Usuario
from ..schemas import (
    SolicitudCreate, SolicitudUpdate, SolicitudResponse,
    PacienteResponse
)

# ✅ DEFINIR EL ROUTER PRIMERO (ESTO ES LO QUE FALTABA)
router = APIRouter(prefix="/solicitudes", tags=["Solicitudes de Cita"])

@router.get("/", response_model=List[SolicitudResponse])
def listar_solicitudes(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1),
    estado: Optional[str] = None,
    leida: Optional[bool] = None,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    """Lista todas las solicitudes de cita"""
    query = db.query(SolicitudCita)
    
    if estado:
        query = query.filter(SolicitudCita.estado == estado)
    if leida is not None:
        query = query.filter(SolicitudCita.leida == leida)
    
    solicitudes = query.order_by(SolicitudCita.fecha_solicitud.desc()).offset(skip).limit(limit).all()
    return solicitudes

@router.post("/", response_model=SolicitudResponse, status_code=status.HTTP_201_CREATED)
def crear_solicitud(
    solicitud_data: SolicitudCreate,
    db: Session = Depends(get_db)
):
    """Crea una nueva solicitud de cita (público, no requiere autenticación)"""
    nueva_solicitud = SolicitudCita(**solicitud_data.model_dump())
    db.add(nueva_solicitud)
    db.commit()
    db.refresh(nueva_solicitud)
    return nueva_solicitud

@router.get("/{solicitud_id}", response_model=SolicitudResponse)
def obtener_solicitud(
    solicitud_id: int,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    """Obtiene una solicitud específica"""
    solicitud = db.query(SolicitudCita).filter(SolicitudCita.id_solicitud == solicitud_id).first()
    if not solicitud:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Solicitud no encontrada"
        )
    return solicitud

@router.put("/{solicitud_id}/marcar-leida")
def marcar_solicitud_leida(
    solicitud_id: int,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    """Marca una solicitud como leída"""
    solicitud = db.query(SolicitudCita).filter(SolicitudCita.id_solicitud == solicitud_id).first()
    if not solicitud:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Solicitud no encontrada"
        )
    
    solicitud.leida = True
    db.commit()
    return {"success": True, "message": "Solicitud marcada como leída"}

@router.post("/{solicitud_id}/confirmar", response_model=PacienteResponse)
def confirmar_solicitud(
    solicitud_id: int,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    """Confirma una solicitud y crea un paciente"""
    solicitud = db.query(SolicitudCita).filter(SolicitudCita.id_solicitud == solicitud_id).first()
    if not solicitud:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Solicitud no encontrada"
        )
    
    # Crear paciente a partir de la solicitud
    nuevo_paciente = Paciente(
        numero_historia=f"HC-{solicitud.id_solicitud:06d}",
        nombres=solicitud.nombre_completo.split()[0] if solicitud.nombre_completo else "",
        apellidos=" ".join(solicitud.nombre_completo.split()[1:]) if len(solicitud.nombre_completo.split()) > 1 else "",
        genero="Otro",
        fecha_nacimiento=datetime.now().date(),  # Usar fecha actual como placeholder
        telefono=solicitud.telefono,
        email=solicitud.email
    )
    
    db.add(nuevo_paciente)
    db.flush()
    
    # Actualizar solicitud
    solicitud.estado = "Confirmada"
    solicitud.id_paciente_creado = nuevo_paciente.id_paciente
    
    db.commit()
    db.refresh(nuevo_paciente)
    
    return PacienteResponse.model_validate(nuevo_paciente)