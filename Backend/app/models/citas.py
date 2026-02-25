from sqlalchemy import Column, Integer, String, DateTime, TIMESTAMP, Text, Enum, ForeignKey, DECIMAL
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from ..database import Base
import enum

class EstadoCita(str, enum.Enum):
    CONFIRMADA = "Confirmada"
    ATENDIDA = "Atendida"
    CANCELADA = "Cancelada"
    INASISTENCIA = "Inasistencia"

class Cita(Base):
    __tablename__ = "citas"
    
    id_cita = Column(Integer, primary_key=True, index=True, autoincrement=True)
    id_paciente = Column(Integer, ForeignKey("pacientes.id_paciente", ondelete="CASCADE"), nullable=False)
    id_doctor = Column(Integer, ForeignKey("empleados.id_empleado"), nullable=False)
    fecha_hora = Column(DateTime, nullable=False)
    motivo_consulta = Column(Text)
    estado = Column(Enum(EstadoCita), default=EstadoCita.CONFIRMADA)
    observaciones = Column(Text)
    fecha_creacion = Column(TIMESTAMP, server_default=func.now())
    fecha_modificacion = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())
    
    # Relaciones
    paciente = relationship("Paciente", back_populates="citas")
    doctor = relationship("Empleado", foreign_keys=[id_doctor], back_populates="citas_doctor")
    detalles = relationship("DetalleCita", back_populates="cita", cascade="all, delete-orphan")
    tratamiento = relationship("Tratamiento", back_populates="cita", uselist=False)

class DetalleCita(Base):
    __tablename__ = "detalle_cita"
    
    id_detalle = Column(Integer, primary_key=True, index=True, autoincrement=True)
    id_cita = Column(Integer, ForeignKey("citas.id_cita", ondelete="CASCADE"), nullable=False)
    id_servicio = Column(Integer, ForeignKey("servicios.id_servicio"), nullable=False)
    cantidad = Column(Integer, default=1)
    precio_unitario = Column(DECIMAL(10, 2), nullable=False)
    subtotal = Column(DECIMAL(10, 2), nullable=False)
    observaciones = Column(Text)
    
    # Relaciones
    cita = relationship("Cita", back_populates="detalles")
    servicio = relationship("Servicio", back_populates="detalles_cita")