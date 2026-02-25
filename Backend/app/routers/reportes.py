from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, extract
from datetime import datetime, date, timedelta
from typing import List, Dict, Any
import json

from ..database import get_db
from ..core.dependencies import get_current_active_user
from ..models import (
    Cita, Tratamiento, Pago, Paciente, 
    Servicio, DetalleCita, Usuario
)

router = APIRouter(prefix="/reportes", tags=["Reportes"])

@router.get("/dashboard")
def reporte_dashboard(
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    hoy = date.today()
    inicio_mes = date(hoy.year, hoy.month, 1)
    
    # Total pacientes
    total_pacientes = db.query(Paciente).filter(Paciente.activo == True).count()
    
    # Citas hoy
    citas_hoy = db.query(Cita).filter(
        func.date(Cita.fecha_hora) == hoy
    ).count()
    
    # Citas pendientes
    citas_pendientes = db.query(Cita).filter(Cita.estado == "Confirmada").count()
    
    # Ingresos hoy
    ingresos_hoy = db.query(func.sum(Pago.monto)).filter(
        func.date(Pago.fecha_pago) == hoy
    ).scalar() or 0
    
    # Ingresos mes
    ingresos_mes = db.query(func.sum(Pago.monto)).filter(
        Pago.fecha_pago >= inicio_mes
    ).scalar() or 0
    
    # Próximas citas
    proximas_citas = db.query(Cita).filter(
        Cita.fecha_hora >= datetime.now(),
        Cita.estado == "Confirmada"
    ).order_by(Cita.fecha_hora).limit(5).all()
    
    # Servicios más solicitados
    top_servicios = db.query(
        Servicio.nombre_servicio,
        func.count(DetalleCita.id_detalle).label('cantidad'),
        func.sum(DetalleCita.subtotal).label('total')
    ).join(
        DetalleCita, Servicio.id_servicio == DetalleCita.id_servicio
    ).group_by(
        Servicio.id_servicio
    ).order_by(
        func.count(DetalleCita.id_detalle).desc()
    ).limit(5).all()
    
    return {
        "resumen": {
            "total_pacientes": total_pacientes,
            "citas_hoy": citas_hoy,
            "citas_pendientes": citas_pendientes,
            "ingresos_hoy": float(ingresos_hoy),
            "ingresos_mes": float(ingresos_mes)
        },
        "proximas_citas": [
            {
                "id_cita": c.id_cita,
                "paciente": f"{c.paciente.nombres} {c.paciente.apellidos}",
                "doctor": f"{c.doctor.nombres} {c.doctor.apellidos}",
                "fecha_hora": c.fecha_hora.isoformat(),
                "motivo": c.motivo_consulta
            } for c in proximas_citas
        ],
        "top_servicios": [
            {
                "servicio": s[0],
                "cantidad": s[1],
                "total": float(s[2])
            } for s in top_servicios
        ]
    }

@router.get("/ingresos")
def reporte_ingresos(
    fecha_inicio: date = Query(..., description="Fecha inicio"),
    fecha_fin: date = Query(..., description="Fecha fin"),
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    pagos = db.query(
        func.date(Pago.fecha_pago).label('fecha'),
        func.count(Pago.id_pago).label('cantidad'),
        func.sum(Pago.monto).label('total')
    ).filter(
        func.date(Pago.fecha_pago) >= fecha_inicio,
        func.date(Pago.fecha_pago) <= fecha_fin
    ).group_by(
        func.date(Pago.fecha_pago)
    ).order_by(
        func.date(Pago.fecha_pago)
    ).all()
    
    return [
        {
            "fecha": p.fecha.isoformat(),
            "cantidad": p.cantidad,
            "total": float(p.total)
        } for p in pagos
    ]

@router.get("/citas")
def reporte_citas(
    fecha_inicio: date = Query(..., description="Fecha inicio"),
    fecha_fin: date = Query(..., description="Fecha fin"),
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    # Citas por estado
    por_estado = db.query(
        Cita.estado,
        func.count(Cita.id_cita).label('cantidad')
    ).filter(
        func.date(Cita.fecha_hora) >= fecha_inicio,
        func.date(Cita.fecha_hora) <= fecha_fin
    ).group_by(Cita.estado).all()
    
    # Citas por día
    por_dia = db.query(
        func.date(Cita.fecha_hora).label('fecha'),
        func.count(Cita.id_cita).label('cantidad')
    ).filter(
        func.date(Cita.fecha_hora) >= fecha_inicio,
        func.date(Cita.fecha_hora) <= fecha_fin
    ).group_by(
        func.date(Cita.fecha_hora)
    ).order_by(
        func.date(Cita.fecha_hora)
    ).all()
    
    return {
        "por_estado": [
            {"estado": e[0], "cantidad": e[1]} for e in por_estado
        ],
        "por_dia": [
            {"fecha": d.fecha.isoformat(), "cantidad": d.cantidad} for d in por_dia
        ]
    }