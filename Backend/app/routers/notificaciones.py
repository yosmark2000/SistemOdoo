from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List

from ..database import get_db
from ..core.dependencies import get_current_active_user
from ..models import Notificacion, Usuario
from ..schemas import NotificacionResponse, NotificacionUpdate

router = APIRouter(prefix="/notificaciones", tags=["Notificaciones"])

@router.get("/", response_model=List[NotificacionResponse])
def listar_notificaciones(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1),
    solo_no_leidas: bool = False,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    query = db.query(Notificacion).filter(Notificacion.id_usuario == current_user.id_usuario)
    
    if solo_no_leidas:
        query = query.filter(Notificacion.leida == False)
    
    return query.order_by(Notificacion.fecha_creacion.desc()).offset(skip).limit(limit).all()

@router.get("/no-leidas/count")
def contar_no_leidas(
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    count = db.query(Notificacion).filter(
        Notificacion.id_usuario == current_user.id_usuario,
        Notificacion.leida == False
    ).count()
    
    return {"count": count}

@router.put("/{notificacion_id}/marcar-leida")
def marcar_como_leida(
    notificacion_id: int,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    notificacion = db.query(Notificacion).filter(
        Notificacion.id_notificacion == notificacion_id,
        Notificacion.id_usuario == current_user.id_usuario
    ).first()
    
    if not notificacion:
        raise HTTPException(status_code=404, detail="Notificación no encontrada")
    
    notificacion.leida = True
    db.commit()
    
    return {"message": "Notificación marcada como leída"}

@router.put("/marcar-todas-leidas")
def marcar_todas_leidas(
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    db.query(Notificacion).filter(
        Notificacion.id_usuario == current_user.id_usuario,
        Notificacion.leida == False
    ).update({"leida": True})
    
    db.commit()
    return {"message": "Todas las notificaciones marcadas como leídas"}