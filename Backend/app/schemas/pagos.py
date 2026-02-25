from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from typing import Optional
from decimal import Decimal
from ..models.pagos import MetodoPago, EstadoPago

class PagoBase(BaseModel):
    id_tratamiento: int
    monto: Decimal = Field(..., gt=0)
    metodo_pago: MetodoPago
    numero_recibo: str
    estado: EstadoPago = EstadoPago.COMPLETADO
    observaciones: Optional[str] = None

class PagoCreate(PagoBase):
    pass

class PagoUpdate(BaseModel):
    estado: Optional[EstadoPago] = None
    observaciones: Optional[str] = None

class PagoResponse(PagoBase):
    id_pago: int
    id_paciente: int
    fecha_pago: datetime
    paciente_nombre: Optional[str] = None
    tratamiento_descripcion: Optional[str] = None
    
    model_config = ConfigDict(from_attributes=True)