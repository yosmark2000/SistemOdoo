from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional

class NotificacionBase(BaseModel):
    tipo: str
    mensaje: str
    leida: bool = False

class NotificacionCreate(NotificacionBase):
    id_usuario: int
    id_solicitud: Optional[int] = None

class NotificacionUpdate(BaseModel):
    leida: Optional[bool] = None

class NotificacionResponse(NotificacionBase):
    id_notificacion: int
    id_usuario: int
    id_solicitud: Optional[int]
    fecha_creacion: datetime
    usuario_username: Optional[str] = None
    
    model_config = ConfigDict(from_attributes=True)