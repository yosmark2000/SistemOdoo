from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/api/roles", tags=["roles"])

@router.get("/", response_model=List[schemas.RolResponse])
def listar_roles(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Lista todos los roles disponibles"""
    roles = db.query(models.Rol).offset(skip).limit(limit).all()
    return roles

@router.get("/{rol_id}", response_model=schemas.RolResponse)
def obtener_rol(
    rol_id: int,
    db: Session = Depends(get_db)
):
    """Obtiene un rol específico por ID"""
    rol = db.query(models.Rol).filter(models.Rol.id == rol_id).first()
    if not rol:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Rol no encontrado"
        )
    return rol

@router.post("/", response_model=schemas.RolResponse, status_code=status.HTTP_201_CREATED)
def crear_rol(
    rol: schemas.RolCreate,
    db: Session = Depends(get_db)
):
    """Crea un nuevo rol (solo administración)"""
    # Verificar si ya existe un rol con ese nombre
    rol_existente = db.query(models.Rol).filter(models.Rol.nombre == rol.nombre).first()
    if rol_existente:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Ya existe un rol con ese nombre"
        )
    
    db_rol = models.Rol(
        nombre=rol.nombre,
        descripcion=rol.descripcion
    )
    db.add(db_rol)
    db.commit()
    db.refresh(db_rol)
    return db_rol

@router.put("/{rol_id}", response_model=schemas.RolResponse)
def actualizar_rol(
    rol_id: int,
    rol_update: schemas.RolCreate,
    db: Session = Depends(get_db)
):
    """Actualiza un rol existente"""
    db_rol = db.query(models.Rol).filter(models.Rol.id == rol_id).first()
    if not db_rol:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Rol no encontrado"
        )
    
    # Verificar si el nuevo nombre ya existe (y no es el mismo rol)
    if rol_update.nombre != db_rol.nombre:
        rol_existente = db.query(models.Rol).filter(models.Rol.nombre == rol_update.nombre).first()
        if rol_existente:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Ya existe un rol con ese nombre"
            )
    
    db_rol.nombre = rol_update.nombre
    db_rol.descripcion = rol_update.descripcion
    
    db.commit()
    db.refresh(db_rol)
    return db_rol

@router.delete("/{rol_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_rol(
    rol_id: int,
    db: Session = Depends(get_db)
):
    """Elimina un rol (solo si no tiene usuarios asociados)"""
    db_rol = db.query(models.Rol).filter(models.Rol.id == rol_id).first()
    if not db_rol:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Rol no encontrado"
        )
    
    # Verificar si hay usuarios con este rol
    usuarios_con_rol = db.query(models.Usuario).filter(models.Usuario.rol_id == rol_id).first()
    if usuarios_con_rol:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No se puede eliminar un rol que tiene usuarios asociados"
        )
    
    db.delete(db_rol)
    db.commit()
    return None