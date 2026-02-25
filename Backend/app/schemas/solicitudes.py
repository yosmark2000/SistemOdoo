from pydantic import BaseModel, ConfigDict
from datetime import date, datetime
from typing import Optional
from ..models.solicitudes import EstadoSolicitud

class SolicitudBase(BaseModel):
    nombre_completo: str
    telefono: str
    email: Optional[str] = None
    fecha_preferida: date
    motivo_consulta: Optional[str] = None

class SolicitudCreate(SolicitudBase):
    pass

class SolicitudUpdate(BaseModel):
    estado: Optional[EstadoSolicitud] = None
    notas_secretaria: Optional[str] = None
    leida: Optional[bool] = None

class SolicitudResponse(SolicitudBase):
    id_solicitud: int
    estado: EstadoSolicitud
    fecha_solicitud: datetime
    leida: bool
    id_paciente_creado: Optional[int] = None
    notas_secretaria: Optional[str] = None
    
    model_config = ConfigDict(from_attributes=True)