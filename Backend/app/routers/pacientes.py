from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from ..database import get_db
from ..core.dependencies import get_current_active_user
from ..core.permissions import requiere_permiso
from ..models import Paciente, Usuario
from ..schemas import PacienteCreate, PacienteUpdate, PacienteResponse

router = APIRouter(prefix="/pacientes", tags=["Pacientes"])

@router.get("/", response_model=List[PacienteResponse])
def listar_pacientes(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    activo: Optional[bool] = None,
    search: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    """
    Lista todos los pacientes con filtros opcionales
    - skip: registros a saltar
    - limit: máximo de registros
    - activo: filtrar por estado
    - search: buscar por nombre, apellido o identificación
    """
    query = db.query(Paciente)
    
    if activo is not None:
        query = query.filter(Paciente.activo == activo)
    
    if search:
        query = query.filter(
            (Paciente.nombres.contains(search)) |
            (Paciente.apellidos.contains(search)) |
            (Paciente.numero_historia.contains(search))
        )
    
    pacientes = query.offset(skip).limit(limit).all()
    return pacientes

@router.get("/{paciente_id}", response_model=PacienteResponse)
def obtener_paciente(
    paciente_id: int,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    """
    Obtiene un paciente por su ID
    """
    paciente = db.query(Paciente).filter(Paciente.id_paciente == paciente_id).first()
    if not paciente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Paciente no encontrado"
        )
    return paciente

@router.post("/", response_model=PacienteResponse, status_code=status.HTTP_201_CREATED)
def crear_paciente(
    paciente_data: PacienteCreate,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    """
    Crea un nuevo paciente
    """
    # Verificar si ya existe por número de historia
    if paciente_data.numero_historia:
        existente = db.query(Paciente).filter(
            Paciente.numero_historia == paciente_data.numero_historia
        ).first()
        if existente:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Ya existe un paciente con ese número de historia"
            )
    
    nuevo_paciente = Paciente(**paciente_data.model_dump())
    db.add(nuevo_paciente)
    db.commit()
    db.refresh(nuevo_paciente)
    
    # Los triggers crearán la historia clínica automáticamente
    return nuevo_paciente

@router.put("/{paciente_id}", response_model=PacienteResponse)
def actualizar_paciente(
    paciente_id: int,
    paciente_data: PacienteUpdate,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    """
    Actualiza un paciente existente
    """
    paciente = db.query(Paciente).filter(Paciente.id_paciente == paciente_id).first()
    if not paciente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Paciente no encontrado"
        )
    
    # Actualizar solo los campos enviados
    update_data = paciente_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(paciente, field, value)
    
    db.commit()
    db.refresh(paciente)
    return paciente

@router.delete("/{paciente_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_paciente(
    paciente_id: int,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    """
    Elimina (desactiva) un paciente
    """
    paciente = db.query(Paciente).filter(Paciente.id_paciente == paciente_id).first()
    if not paciente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Paciente no encontrado"
        )
    
    paciente.activo = False
    db.commit()
    
    return None