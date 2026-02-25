from pydantic import BaseModel, ConfigDict, Json
from datetime import datetime
from typing import Optional, List, Dict, Any

class HistoriaClinicaBase(BaseModel):
    antecedentes_personales: Optional[str] = None
    antecedentes_familiares: Optional[str] = None
    medicamentos_actuales: Optional[str] = None

class HistoriaClinicaCreate(HistoriaClinicaBase):
    id_paciente: int

class HistoriaClinicaUpdate(HistoriaClinicaBase):
    pass

class HistoriaClinicaResponse(HistoriaClinicaBase):
    id_historia: int
    id_paciente: int
    numero_historia: str
    fecha_apertura: datetime
    ultima_actualizacion: datetime
    paciente_nombre: Optional[str] = None
    
    model_config = ConfigDict(from_attributes=True)

class OdontogramaBase(BaseModel):
    datos_dentales_json: Dict[str, Any]
    observaciones: Optional[str] = None

class OdontogramaCreate(OdontogramaBase):
    id_historia: int

class OdontogramaResponse(OdontogramaBase):
    id_odontograma: int
    id_historia: int
    fecha_registro: datetime
    
    model_config = ConfigDict(from_attributes=True)