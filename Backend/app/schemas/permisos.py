from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional, List

class PermisoBase(BaseModel):
    nombre_permiso: str
    modulo: str
    codigo_permiso: str
    descripcion: Optional[str] = None

class PermisoCreate(PermisoBase):
    pass

class PermisoResponse(PermisoBase):
    id_permiso: int
    
    model_config = ConfigDict(from_attributes=True)

class DetalleRolPermisoBase(BaseModel):
    id_rol: int
    id_permiso: int

class DetalleRolPermisoCreate(DetalleRolPermisoBase):
    pass

class DetalleRolPermisoResponse(DetalleRolPermisoBase):
    id_detalle: int
    fecha_asignacion: datetime
    
    model_config = ConfigDict(from_attributes=True)

class RolConPermisosResponse(BaseModel):
    id_rol: int
    nombre_rol: str
    permisos: List[PermisoResponse] = []