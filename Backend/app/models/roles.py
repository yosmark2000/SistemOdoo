from sqlalchemy import Column, Integer, String, Text, TIMESTAMP, Boolean
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from ..database import Base

class Rol(Base):
    __tablename__ = "roles"
    
    id_rol = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nombre_rol = Column(String(50), unique=True, nullable=False, index=True)
    descripcion = Column(Text)
    fecha_creacion = Column(TIMESTAMP, server_default=func.now())
    
    # Relaciones
    usuarios = relationship("Usuario", back_populates="rol")
    permisos = relationship("DetalleRolPermiso", back_populates="rol", cascade="all, delete-orphan")