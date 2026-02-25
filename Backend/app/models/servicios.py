from sqlalchemy import Column, Integer, String, Text, DECIMAL, Boolean, TIMESTAMP
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from ..database import Base

class Servicio(Base):
    __tablename__ = "servicios"
    
    id_servicio = Column(Integer, primary_key=True, index=True, autoincrement=True)
    codigo_servicio = Column(String(20), unique=True, nullable=False, index=True)
    nombre_servicio = Column(String(150), nullable=False)
    descripcion = Column(Text)
    precio_base = Column(DECIMAL(10, 2), nullable=False)
    duracion_minutos = Column(Integer, default=30)
    categoria = Column(String(50))
    activo = Column(Boolean, default=True)
    fecha_creacion = Column(TIMESTAMP, server_default=func.now())
    
    # Relaciones
    detalles_cita = relationship("DetalleCita", back_populates="servicio")