from pydantic import BaseModel, EmailStr, ConfigDict, Field
from datetime import date, datetime
from typing import Optional
from ..models.pacientes import Genero

class PacienteBase(BaseModel):
    numero_historia: Optional[str] = None
    nombres: str
    apellidos: str
    genero: Genero
    fecha_nacimiento: date
    telefono: str
    email: Optional[EmailStr] = None
    direccion: Optional[str] = None
    tipo_sangre: Optional[str] = None
    alergias: Optional[str] = None
    observaciones_medicas: Optional[str] = None

class PacienteCreate(PacienteBase):
    pass

class PacienteUpdate(BaseModel):
    nombres: Optional[str] = None
    apellidos: Optional[str] = None
    telefono: Optional[str] = None
    email: Optional[EmailStr] = None
    direccion: Optional[str] = None
    alergias: Optional[str] = None
    observaciones_medicas: Optional[str] = None

class PacienteResponse(PacienteBase):
    id_paciente: int
    fecha_registro: datetime
    activo: bool
    
    model_config = ConfigDict(from_attributes=True)