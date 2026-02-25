from pydantic import BaseModel
from datetime import date
from typing import List, Dict, Any

class DashboardResumen(BaseModel):
    total_pacientes: int
    total_citas_hoy: int
    citas_pendientes: int
    ingresos_hoy: float
    ingresos_mes: float

class CitaProxima(BaseModel):
    id_cita: int
    paciente: str
    doctor: str
    fecha_hora: str
    motivo: str

class TopServicio(BaseModel):
    servicio: str
    cantidad: int
    total: float

class DashboardResponse(BaseModel):
    resumen: DashboardResumen
    proximas_citas: List[CitaProxima]
    servicios_mas_solicitados: List[TopServicio]
    citas_por_estado: Dict[str, int]