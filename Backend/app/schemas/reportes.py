from pydantic import BaseModel, ConfigDict, Json
from datetime import date, datetime
from typing import Optional, Any

class ReporteBase(BaseModel):
    tipo_reporte: str
    fecha_inicio: Optional[date] = None
    fecha_fin: Optional[date] = None
    datos_json: Optional[Any] = None

class ReporteCreate(ReporteBase):
    id_empleado: int

class ReporteResponse(ReporteBase):
    id_reporte: int
    id_empleado: int
    fecha_generacion: datetime
    empleado_nombre: Optional[str] = None
    
    model_config = ConfigDict(from_attributes=True)