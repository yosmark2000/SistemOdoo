from pydantic import BaseModel, ConfigDict, EmailStr
from datetime import date, datetime
from typing import Optional
from ..models.empleados import TipoEmpleado

class EmpleadoBase(BaseModel):
    nombres: str
    apellidos: str
    tipo_empleado: TipoEmpleado
    fecha_contratacion: date
    especialidad: Optional[str] = None
    numero_licencia: Optional[str] = None
    telefono: Optional[str] = None
    activo: bool = True

class EmpleadoCreate(EmpleadoBase):
    id_usuario: int
    username: str
    email: EmailStr
    password: str

class EmpleadoUpdate(BaseModel):
    nombres: Optional[str] = None
    apellidos: Optional[str] = None
    especialidad: Optional[str] = None
    numero_licencia: Optional[str] = None
    telefono: Optional[str] = None
    activo: Optional[bool] = None

class EmpleadoResponse(EmpleadoBase):
    id_empleado: int
    id_usuario: int
    fecha_registro: datetime
    usuario_username: Optional[str] = None
    usuario_email: Optional[str] = None
    
    model_config = ConfigDict(from_attributes=True)