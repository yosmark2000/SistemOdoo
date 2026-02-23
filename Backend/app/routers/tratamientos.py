from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime

from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/api/tratamientos", tags=["tratamientos"])

# Validaciones de negocio (HU-04)
def validar_registro_tratamiento(db: Session, tratamiento: schemas.TratamientoCreate):
    """
    Valida las reglas de negocio para el registro de tratamiento:
    - La cita debe existir
    - La cita debe estar COMPLETADA (no se puede registrar tratamiento si no se atendió)
    - No puede haber un tratamiento previo para la misma cita (unique)
    - El paciente debe existir
    """
    # Verificar que la cita existe
    cita = db.query(models.Cita).filter(models.Cita.id == tratamiento.cita_id).first()
    if not cita:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="La cita especificada no existe"
        )
    
    # Verificar que la cita está completada (regla de negocio)
    if cita.estado != "COMPLETADA":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Solo se pueden registrar tratamientos para citas COMPLETADAS"
        )
    
    # Verificar que no existe ya un tratamiento para esta cita
    tratamiento_existente = db.query(models.Tratamiento).filter(
        models.Tratamiento.cita_id == tratamiento.cita_id
    ).first()
    if tratamiento_existente:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Ya existe un tratamiento registrado para esta cita"
        )
    
    # Verificar que el paciente existe
    paciente = db.query(models.Paciente).filter(models.Paciente.id == cita.paciente_id).first()
    if not paciente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="El paciente asociado a la cita no existe"
        )
    
    return cita, paciente

# ==================== ENDPOINTS CRUD ====================

@router.post("/", response_model=schemas.TratamientoResponse, status_code=status.HTTP_201_CREATED)
def crear_tratamiento(
    tratamiento: schemas.TratamientoCreate,
    db: Session = Depends(get_db)
):
    """
    HU-04: Registro de tratamiento por el doctor
    
    Crea un nuevo tratamiento asociado a una cita completada.
    - La cita debe estar en estado COMPLETADA
    - No puede haber otro tratamiento para la misma cita
    - Campos obligatorios: descripcion, monto_cobrado
    """
    # Validar reglas de negocio
    cita, paciente = validar_registro_tratamiento(db, tratamiento)
    
    # Crear el tratamiento
    db_tratamiento = models.Tratamiento(
        cita_id=tratamiento.cita_id,
        paciente_id=paciente.id,  # Se obtiene automáticamente
        descripcion=tratamiento.descripcion,
        diagnostico=tratamiento.diagnostico,
        monto_cobrado=tratamiento.monto_cobrado,
        observaciones=tratamiento.observaciones,
        diente=tratamiento.diente,
        cuadrante=tratamiento.cuadrante
    )
    
    db.add(db_tratamiento)
    db.commit()
    db.refresh(db_tratamiento)
    
    return db_tratamiento

@router.get("/", response_model=List[schemas.TratamientoResponse])
def listar_tratamientos(
    skip: int = 0,
    limit: int = 100,
    paciente_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    """
    Lista todos los tratamientos con filtros opcionales
    - Por paciente
    - Por fecha (se puede implementar después)
    """
    query = db.query(models.Tratamiento)
    
    if paciente_id:
        query = query.filter(models.Tratamiento.paciente_id == paciente_id)
    
    tratamientos = query.order_by(models.Tratamiento.fecha_registro.desc()).offset(skip).limit(limit).all()
    return tratamientos

@router.get("/{tratamiento_id}", response_model=schemas.TratamientoResponse)
def obtener_tratamiento(
    tratamiento_id: int,
    db: Session = Depends(get_db)
):
    """Obtiene un tratamiento específico por su ID"""
    tratamiento = db.query(models.Tratamiento).filter(models.Tratamiento.id == tratamiento_id).first()
    if not tratamiento:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tratamiento no encontrado"
        )
    return tratamiento

@router.get("/cita/{cita_id}", response_model=schemas.TratamientoResponse)
def obtener_tratamiento_por_cita(
    cita_id: int,
    db: Session = Depends(get_db)
):
    """Obtiene el tratamiento asociado a una cita específica"""
    tratamiento = db.query(models.Tratamiento).filter(models.Tratamiento.cita_id == cita_id).first()
    if not tratamiento:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No hay tratamiento registrado para esta cita"
        )
    return tratamiento

@router.put("/{tratamiento_id}", response_model=schemas.TratamientoResponse)
def actualizar_tratamiento(
    tratamiento_id: int,
    tratamiento_update: schemas.TratamientoUpdate,
    db: Session = Depends(get_db)
):
    """
    Actualiza un tratamiento existente
    - Solo permitido en casos especiales (edición)
    - No se puede cambiar cita_id ni paciente_id
    """
    db_tratamiento = db.query(models.Tratamiento).filter(models.Tratamiento.id == tratamiento_id).first()
    if not db_tratamiento:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tratamiento no encontrado"
        )
    
    # Actualizar solo los campos proporcionados
    update_data = tratamiento_update.dict(exclude_unset=True)
    
    # Validar campos obligatorios si se actualizan
    if "descripcion" in update_data and not update_data["descripcion"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="La descripción no puede estar vacía"
        )
    
    if "monto_cobrado" in update_data and update_data["monto_cobrado"] <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El monto cobrado debe ser mayor a 0"
        )
    
    for key, value in update_data.items():
        setattr(db_tratamiento, key, value)
    
    db.commit()
    db.refresh(db_tratamiento)
    return db_tratamiento

@router.delete("/{tratamiento_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_tratamiento(
    tratamiento_id: int,
    db: Session = Depends(get_db)
):
    """
    Elimina un tratamiento (solo administrativo)
    - Por política, mejor deshabilitar que eliminar
    - Se mantiene por completitud del CRUD
    """
    db_tratamiento = db.query(models.Tratamiento).filter(models.Tratamiento.id == tratamiento_id).first()
    if not db_tratamiento:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tratamiento no encontrado"
        )
    
    db.delete(db_tratamiento)
    db.commit()
    return None