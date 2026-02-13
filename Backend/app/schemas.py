from pydantic import BaseModel, EmailStr # pyright: ignore[reportMissingImports]
from datetime import datetime
from typing import Optional

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class LoginResponse(BaseModel):
    success: bool
    message: str
    data: dict

class UsuarioResponse(BaseModel):
    id: int
    email: str
    nombre: str
    rol: str
    created_at: datetime

    class Config:
        from_attributes = True