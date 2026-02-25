from sqlalchemy import Column, Integer, String, TIMESTAMP, Text, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from ..database import Base

class HistoriaClinica(Base):
    __tablename__ = "historias_clinicas"
    
    id_historia = Column(Integer, primary_key=True, index=True, autoincrement=True)
    id_paciente = Column(Integer, ForeignKey("pacientes.id_paciente", ondelete="CASCADE"), unique=True, nullable=False)
    numero_historia = Column(String(20), unique=True, nullable=False)
    fecha_apertura = Column(TIMESTAMP, server_default=func.now())
    antecedentes_personales = Column(Text)
    antecedentes_familiares = Column(Text)
    medicamentos_actuales = Column(Text)
    ultima_actualizacion = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())
    
    # Relaciones
    paciente = relationship("Paciente", back_populates="historia_clinica")
    tratamientos = relationship("Tratamiento", back_populates="historia")
    odontogramas = relationship("Odontograma", back_populates="historia", cascade="all, delete-orphan")

class Odontograma(Base):
    __tablename__ = "odontogramas"
    
    id_odontograma = Column(Integer, primary_key=True, index=True, autoincrement=True)
    id_historia = Column(Integer, ForeignKey("historias_clinicas.id_historia", ondelete="CASCADE"), nullable=False)
    fecha_registro = Column(TIMESTAMP, server_default=func.now())
    datos_dentales_json = Column(Text)  # Almacenar JSON string
    observaciones = Column(Text)
    
    # Relaciones
    historia = relationship("HistoriaClinica", back_populates="odontogramas")