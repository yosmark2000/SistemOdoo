from sqlalchemy import Column, Integer, String, TIMESTAMP, Text, Boolean, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from ..database import Base

class Notificacion(Base):
    __tablename__ = "notificaciones"
    
    id_notificacion = Column(Integer, primary_key=True, index=True, autoincrement=True)
    id_usuario = Column(Integer, ForeignKey("usuarios.id_usuario", ondelete="CASCADE"), nullable=False)
    id_solicitud = Column(Integer, ForeignKey("solicitudes_cita.id_solicitud", ondelete="CASCADE"), nullable=True)
    tipo = Column(String(50), nullable=False)
    mensaje = Column(Text, nullable=False)
    leida = Column(Boolean, default=False)
    fecha_creacion = Column(TIMESTAMP, server_default=func.now())
    
    # Relaciones
    usuario = relationship("Usuario", back_populates="notificaciones")
    solicitud = relationship("SolicitudCita", back_populates="notificaciones")