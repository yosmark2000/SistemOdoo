from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from ..database import get_db
from ..core.dependencies import get_current_active_user
from ..models import Permiso, DetalleRolPermiso, Rol, Usuario
from ..schemas import PermisoCreate, PermisoResponse, DetalleRolPermisoCreate, RolConPermisosResponse

router = APIRouter(prefix="/permisos", tags=["Permisos"])

@router.get("/", response_model=List[PermisoResponse])
def listar_permisos(
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    return db.query(Permiso).all()

@router.post("/", response_model=PermisoResponse, status_code=201)
def crear_permiso(
    permiso_data: PermisoCreate,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    permiso = Permiso(**permiso_data.model_dump())
    db.add(permiso)
    db.commit()
    db.refresh(permiso)
    return permiso

@router.get("/rol/{rol_id}", response_model=RolConPermisosResponse)
def get_permisos_rol(
    rol_id: int,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    rol = db.query(Rol).filter(Rol.id_rol == rol_id).first()
    if not rol:
        raise HTTPException(status_code=404, detail="Rol no encontrado")
    
    permisos = db.query(Permiso).join(
        DetalleRolPermiso, Permiso.id_permiso == DetalleRolPermiso.id_permiso
    ).filter(DetalleRolPermiso.id_rol == rol_id).all()
    
    return {
        "id_rol": rol.id_rol,
        "nombre_rol": rol.nombre_rol,
        "permisos": permisos
    }

@router.post("/asignar")
def asignar_permiso_rol(
    data: DetalleRolPermisoCreate,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    detalle = DetalleRolPermiso(**data.model_dump())
    db.add(detalle)
    db.commit()
    return {"message": "Permiso asignado correctamente"}

@router.delete("/asignar/{id_detalle}")
def eliminar_permiso_rol(
    id_detalle: int,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    detalle = db.query(DetalleRolPermiso).filter(DetalleRolPermiso.id_detalle == id_detalle).first()
    if not detalle:
        raise HTTPException(status_code=404, detail="Asignación no encontrada")
    
    db.delete(detalle)
    db.commit()
    return {"message": "Permiso removido correctamente"}