from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from ..database import get_db
from ..core.dependencies import get_current_active_user
from ..core.security import get_password_hash
from ..models import Empleado, Usuario
from ..schemas import EmpleadoCreate, EmpleadoUpdate, EmpleadoResponse

router = APIRouter(prefix="/empleados", tags=["Empleados"])

@router.get("/", response_model=List[EmpleadoResponse])
def listar_empleados(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1),
    tipo: Optional[str] = None,
    activo: Optional[bool] = None,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    query = db.query(Empleado)
    if tipo:
        query = query.filter(Empleado.tipo_empleado == tipo)
    if activo is not None:
        query = query.filter(Empleado.activo == activo)
    
    empleados = query.offset(skip).limit(limit).all()
    return empleados

@router.get("/{empleado_id}", response_model=EmpleadoResponse)
def obtener_empleado(
    empleado_id: int,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    empleado = db.query(Empleado).filter(Empleado.id_empleado == empleado_id).first()
    if not empleado:
        raise HTTPException(status_code=404, detail="Empleado no encontrado")
    return empleado

@router.post("/", response_model=EmpleadoResponse, status_code=201)
def crear_empleado(
    empleado_data: EmpleadoCreate,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    # Crear usuario primero
    usuario = Usuario(
        username=empleado_data.username,
        email=empleado_data.email,
        password_hash=get_password_hash(empleado_data.password),
        id_rol=1 if empleado_data.tipo_empleado == "Secretaria" else 2,
        activo=True
    )
    db.add(usuario)
    db.flush()
    
    # Crear empleado
    empleado = Empleado(
        **empleado_data.model_dump(exclude={'username', 'email', 'password'}),
        id_usuario=usuario.id_usuario
    )
    db.add(empleado)
    db.commit()
    db.refresh(empleado)
    return empleado

@router.put("/{empleado_id}", response_model=EmpleadoResponse)
def actualizar_empleado(
    empleado_id: int,
    empleado_data: EmpleadoUpdate,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    empleado = db.query(Empleado).filter(Empleado.id_empleado == empleado_id).first()
    if not empleado:
        raise HTTPException(status_code=404, detail="Empleado no encontrado")
    
    update_data = empleado_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(empleado, field, value)
    
    db.commit()
    db.refresh(empleado)
    return empleado