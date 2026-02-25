from sqlalchemy import Column, Integer, String, Date, Boolean, TIMESTAMP, Text, Enum
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from ..database import Base
import enum

class Genero(str, enum.Enum):
    MASCULINO = "Masculino"
    FEMENINO = "Femenino"
    OTRO = "Otro"

class Paciente(Base):
    __tablename__ = "pacientes"
    
    id_paciente = Column(Integer, primary_key=True, index=True, autoincrement=True)
    numero_historia = Column(String(20), unique=True, nullable=False, index=True)
    nombres = Column(String(100), nullable=False)
    apellidos = Column(String(100), nullable=False)
    genero = Column(Enum(Genero), nullable=False)
    fecha_nacimiento = Column(Date, nullable=False)
    telefono = Column(String(20), nullable=False)
    email = Column(String(100), nullable=True)
    direccion = Column(Text)
    tipo_sangre = Column(String(5))
    alergias = Column(Text)
    observaciones_medicas = Column(Text)
    fecha_registro = Column(TIMESTAMP, server_default=func.now())
    activo = Column(Boolean, default=True)
    
    # Relaciones
    citas = relationship("Cita", back_populates="paciente", cascade="all, delete-orphan")
    historia_clinica = relationship("HistoriaClinica", back_populates="paciente", uselist=False, cascade="all, delete-orphan")
    tratamientos = relationship("Tratamiento", back_populates="paciente")
    pagos = relationship("Pago", back_populates="paciente")
    solicitudes_creadas = relationship("SolicitudCita", back_populates="paciente_creado", foreign_keys="SolicitudCita.id_paciente_creado")