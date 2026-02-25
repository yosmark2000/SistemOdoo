from sqlalchemy import Column, Integer, String, TIMESTAMP, Text, DECIMAL, Enum, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from ..database import Base
import enum

class EstadoTratamiento(str, enum.Enum):
    COMPLETADO = "Completado"
    PENDIENTE_PAGO = "Pendiente Pago"

class Tratamiento(Base):
    __tablename__ = "tratamientos"
    
    id_tratamiento = Column(Integer, primary_key=True, index=True, autoincrement=True)
    id_cita = Column(Integer, ForeignKey("citas.id_cita", ondelete="CASCADE"), nullable=False)
    id_paciente = Column(Integer, ForeignKey("pacientes.id_paciente", ondelete="CASCADE"), nullable=False)
    id_doctor = Column(Integer, ForeignKey("empleados.id_empleado"), nullable=False)
    id_historia = Column(Integer, ForeignKey("historias_clinicas.id_historia"), nullable=False)
    fecha_tratamiento = Column(TIMESTAMP, server_default=func.now())
    descripcion = Column(Text, nullable=False)
    diagnostico = Column(Text)
    observaciones = Column(Text)
    monto_total = Column(DECIMAL(10, 2), nullable=False)
    estado = Column(Enum(EstadoTratamiento), default=EstadoTratamiento.COMPLETADO)
    
    # Relaciones
    cita = relationship("Cita", back_populates="tratamiento")
    paciente = relationship("Paciente", back_populates="tratamientos")
    doctor = relationship("Empleado", back_populates="tratamientos")
    historia = relationship("HistoriaClinica", back_populates="tratamientos")
    pagos = relationship("Pago", back_populates="tratamiento", cascade="all, delete-orphan")