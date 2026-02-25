from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from typing import Optional
from decimal import Decimal
from ..models.tratamientos import EstadoTratamiento

class TratamientoBase(BaseModel):
    id_cita: int
    descripcion: str = Field(..., min_length=1)
    diagnostico: Optional[str] = None
    observaciones: Optional[str] = None
    monto_total: Decimal = Field(..., gt=0)
    estado: EstadoTratamiento = EstadoTratamiento.COMPLETADO

class TratamientoCreate(TratamientoBase):
    pass

class TratamientoUpdate(BaseModel):
    descripcion: Optional[str] = None
    diagnostico: Optional[str] = None
    observaciones: Optional[str] = None
    estado: Optional[EstadoTratamiento] = None

class TratamientoResponse(TratamientoBase):
    id_tratamiento: int
    id_paciente: int
    id_doctor: int
    id_historia: int
    fecha_tratamiento: datetime
    paciente_nombre: Optional[str] = None
    doctor_nombre: Optional[str] = None
    cita_fecha: Optional[datetime] = None
    
    model_config = ConfigDict(from_attributes=True)