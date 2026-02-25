from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..models import Usuario, Permiso, DetalleRolPermiso

def verificar_permiso(usuario: Usuario, permiso_codigo: str, db: Session) -> bool:
    """Verifica si un usuario tiene un permiso específico"""
    if not usuario or not usuario.activo:
        return False
    
    # Buscar el permiso en la base de datos
    permiso = db.query(Permiso).filter(Permiso.codigo_permiso == permiso_codigo).first()
    if not permiso:
        return False
    
    # Verificar si el rol del usuario tiene el permiso
    tiene_permiso = db.query(DetalleRolPermiso).filter(
        DetalleRolPermiso.id_rol == usuario.id_rol,
        DetalleRolPermiso.id_permiso == permiso.id_permiso
    ).first()
    
    return tiene_permiso is not None

def requiere_permiso(permiso_codigo: str):
    """Decorador para verificar permisos en endpoints"""
    def decorator(func):
        async def wrapper(*args, **kwargs):
            # Obtener usuario actual de los kwargs
            usuario_actual = kwargs.get('usuario_actual')
            db = kwargs.get('db')
            
            if not usuario_actual or not db:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="No autorizado"
                )
            
            if not verificar_permiso(usuario_actual, permiso_codigo, db):
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail=f"No tiene permiso: {permiso_codigo}"
                )
            
            return await func(*args, **kwargs)
        return wrapper
    return decorator