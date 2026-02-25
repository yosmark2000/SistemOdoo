from sqlalchemy import Column, Integer, String, TIMESTAMP, Text, DECIMAL, Enum, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from ..database import Base
import enum

class MetodoPago(str, enum.Enum):
    EFECTIVO = "Efectivo"
    TARJETA = "Tarjeta"
    TRANSFERENCIA = "Transferencia"
    OTRO = "Otro"

class EstadoPago(str, enum.Enum):
    COMPLETADO = "Completado"
    PENDIENTE = "Pendiente"
    CANCELADO = "Cancelado"

class Pago(Base):
    __tablename__ = "pagos"
    
    id_pago = Column(Integer, primary_key=True, index=True, autoincrement=True)
    id_tratamiento = Column(Integer, ForeignKey("tratamientos.id_tratamiento", ondelete="CASCADE"), nullable=False)
    id_paciente = Column(Integer, ForeignKey("pacientes.id_paciente", ondelete="CASCADE"), nullable=False)
    monto = Column(DECIMAL(10, 2), nullable=False)
    metodo_pago = Column(Enum(MetodoPago), nullable=False)
    fecha_pago = Column(TIMESTAMP, server_default=func.now())
    numero_recibo = Column(String(50), unique=True, nullable=False)
    estado = Column(Enum(EstadoPago), default=EstadoPago.COMPLETADO)
    observaciones = Column(Text)
    
    # Relaciones
    tratamiento = relationship("Tratamiento", back_populates="pagos")
    paciente = relationship("Paciente", back_populates="pagos")