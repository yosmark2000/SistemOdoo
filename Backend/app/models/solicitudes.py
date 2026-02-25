from sqlalchemy import Column, Integer, String, Date, TIMESTAMP, Text, Enum, Boolean, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from ..database import Base
import enum

class EstadoSolicitud(str, enum.Enum):
    PENDIENTE = "Pendiente"
    CONFIRMADA = "Confirmada"
    RECHAZADA = "Rechazada"
    PROCESADA = "Procesada"

class SolicitudCita(Base):
    __tablename__ = "solicitudes_cita"
    
    id_solicitud = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nombre_completo = Column(String(200), nullable=False)
    telefono = Column(String(20), nullable=False)
    email = Column(String(100))
    fecha_preferida = Column(Date, nullable=False)
    motivo_consulta = Column(Text)
    estado = Column(Enum(EstadoSolicitud), default=EstadoSolicitud.PENDIENTE)
    fecha_solicitud = Column(TIMESTAMP, server_default=func.now())
    leida = Column(Boolean, default=False)
    id_paciente_creado = Column(Integer, ForeignKey("pacientes.id_paciente", ondelete="SET NULL"), nullable=True)
    notas_secretaria = Column(Text)
    
    # Relaciones
    paciente_creado = relationship("Paciente", foreign_keys=[id_paciente_creado])
    notificaciones = relationship("Notificacion", back_populates="solicitud", cascade="all, delete-orphan")