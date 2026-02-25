from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from typing import Optional, List
from decimal import Decimal
from ..models.citas import EstadoCita

class DetalleCitaBase(BaseModel):
    id_servicio: int
    cantidad: int = Field(default=1, ge=1)
    precio_unitario: Decimal = Field(..., gt=0)
    observaciones: Optional[str] = None

class DetalleCitaCreate(DetalleCitaBase):
    pass

class DetalleCitaResponse(DetalleCitaBase):
    id_detalle: int
    subtotal: Decimal
    servicio_nombre: Optional[str] = None
    
    model_config = ConfigDict(from_attributes=True)

class CitaBase(BaseModel):
    id_paciente: int
    id_doctor: int
    fecha_hora: datetime
    motivo_consulta: Optional[str] = None
    estado: EstadoCita = EstadoCita.CONFIRMADA
    observaciones: Optional[str] = None

class CitaCreate(CitaBase):
    detalles: List[DetalleCitaCreate] = []

class CitaUpdate(BaseModel):
    fecha_hora: Optional[datetime] = None
    estado: Optional[EstadoCita] = None
    observaciones: Optional[str] = None
    detalles: Optional[List[DetalleCitaCreate]] = None

class CitaResponse(CitaBase):
    id_cita: int
    fecha_creacion: datetime
    fecha_modificacion: datetime
    detalles: List[DetalleCitaResponse] = []
    paciente_nombre: Optional[str] = None
    doctor_nombre: Optional[str] = None
    
    model_config = ConfigDict(from_attributes=True)

class CitaDetailResponse(CitaResponse):
    total: Decimal = Field(default=0, alias="total")
    
    def calculate_total(self):
        self.total = sum(d.subtotal for d in self.detalles)