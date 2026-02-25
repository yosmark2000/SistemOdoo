from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional
from decimal import Decimal

class ServicioBase(BaseModel):
    codigo_servicio: str
    nombre_servicio: str
    descripcion: Optional[str] = None
    precio_base: Decimal
    duracion_minutos: int = 30
    categoria: Optional[str] = None
    activo: bool = True

class ServicioCreate(ServicioBase):
    pass

class ServicioUpdate(BaseModel):
    nombre_servicio: Optional[str] = None
    descripcion: Optional[str] = None
    precio_base: Optional[Decimal] = None
    duracion_minutos: Optional[int] = None
    categoria: Optional[str] = None
    activo: Optional[bool] = None

class ServicioResponse(ServicioBase):
    id_servicio: int
    fecha_creacion: datetime
    
    model_config = ConfigDict(from_attributes=True)