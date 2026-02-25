from pydantic import BaseModel, EmailStr, ConfigDict
from datetime import datetime
from typing import Optional

class UsuarioBase(BaseModel):
    username: str
    email: EmailStr
    id_rol: int
    activo: bool = True

class UsuarioCreate(UsuarioBase):
    password: str

class UsuarioUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None
    activo: Optional[bool] = None

class UsuarioResponse(UsuarioBase):
    id_usuario: int
    fecha_creacion: datetime
    ultimo_acceso: Optional[datetime] = None
    
    model_config = ConfigDict(from_attributes=True)