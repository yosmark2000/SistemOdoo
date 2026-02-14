from pydantic import BaseModel, EmailStr # pyright: ignore[reportMissingImports]
from datetime import datetime
from typing import Optional

class UsuarioBase(BaseModel):
    nombre: str
    apellido: str
    correo: EmailStr

class UsuarioCreate(UsuarioBase):
    contraseña: str

class UsuarioUpdate(BaseModel):
    nombre: Optional[str] = None
    apellido: Optional[str] = None
    correo: Optional[EmailStr] = None
    contraseña: Optional[str] = None

class UsuarioResponse(UsuarioBase):
    id: int
    
    class Config:
        from_attributes = True  # Para SQLAlchemy 2.0
        # orm_mode = True  # Para versiones anteriores

class LoginRequest(BaseModel):
    correo: EmailStr  
    contraseña: str   

class LoginResponse(BaseModel):
    success: bool
    message: str
    token: Optional[str] = None
    usuario: Optional[UsuarioResponse] = None