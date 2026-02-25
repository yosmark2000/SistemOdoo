from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional

class RolBase(BaseModel):
    nombre_rol: str
    descripcion: Optional[str] = None

class RolCreate(RolBase):
    pass

class RolResponse(RolBase):
    id_rol: int
    fecha_creacion: datetime
    
    model_config = ConfigDict(from_attributes=True)