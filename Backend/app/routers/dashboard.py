from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import date, datetime

from ..database import get_db
from ..core.dependencies import get_current_active_user
from ..models import Usuario
from .reportes import reporte_dashboard

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

@router.get("/")
def get_dashboard(
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    """Obtiene datos resumidos para el dashboard principal"""
    return reporte_dashboard(db, current_user)

@router.get("/secretaria")
def dashboard_secretaria(
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    """Dashboard específico para secretarias"""
    data = reporte_dashboard(db, current_user)
    
    # Agregar datos específicos para secretaria
    from ..models import SolicitudCita
    solicitudes_pendientes = db.query(SolicitudCita).filter(
        SolicitudCita.estado == "Pendiente"
    ).count()
    
    data["solicitudes_pendientes"] = solicitudes_pendientes
    return data

@router.get("/doctor")
def dashboard_doctor(
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    """Dashboard específico para doctores"""
    data = reporte_dashboard(db, current_user)
    
    # Agregar datos específicos para doctor
    from ..models import Tratamiento
    tratamientos_hoy = db.query(Tratamiento).filter(
        func.date(Tratamiento.fecha_tratamiento) == date.today()
    ).count()
    
    data["tratamientos_hoy"] = tratamientos_hoy
    return data