from sqlalchemy import Column, Integer, String, Date, Boolean, TIMESTAMP, ForeignKey, Enum
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from ..database import Base
import enum

class TipoEmpleado(str, enum.Enum):
    SECRETARIA = "Secretaria"
    DOCTOR = "Doctor"

class Empleado(Base):
    __tablename__ = "empleados"
    
    id_empleado = Column(Integer, primary_key=True, index=True, autoincrement=True)
    id_usuario = Column(Integer, ForeignKey("usuarios.id_usuario", ondelete="CASCADE"), unique=True, nullable=False)
    nombres = Column(String(100), nullable=False)
    apellidos = Column(String(100), nullable=False)
    tipo_empleado = Column(Enum(TipoEmpleado), nullable=False)
    fecha_contratacion = Column(Date, nullable=False)
    especialidad = Column(String(100), nullable=True)
    numero_licencia = Column(String(50), nullable=True)
    telefono = Column(String(20))
    activo = Column(Boolean, default=True)
    fecha_registro = Column(TIMESTAMP, server_default=func.now())
    
    # Relaciones
    usuario = relationship("Usuario", back_populates="empleado")
    citas_doctor = relationship("Cita", back_populates="doctor", foreign_keys="Cita.id_doctor")
    tratamientos = relationship("Tratamiento", back_populates="doctor")
    reportes = relationship("Reporte", back_populates="empleado")