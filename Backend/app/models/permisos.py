from sqlalchemy import Column, Integer, String, Text, TIMESTAMP, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from ..database import Base

class Permiso(Base):
    __tablename__ = "permisos"
    
    id_permiso = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nombre_permiso = Column(String(100), nullable=False)
    modulo = Column(String(50), nullable=False)
    codigo_permiso = Column(String(50), unique=True, nullable=False)
    descripcion = Column(Text)
    
    # Relaciones
    roles = relationship("DetalleRolPermiso", back_populates="permiso", cascade="all, delete-orphan")

class DetalleRolPermiso(Base):
    __tablename__ = "detalle_rol_permiso"
    
    id_detalle = Column(Integer, primary_key=True, index=True, autoincrement=True)
    id_rol = Column(Integer, ForeignKey("roles.id_rol", ondelete="CASCADE"), nullable=False)
    id_permiso = Column(Integer, ForeignKey("permisos.id_permiso", ondelete="CASCADE"), nullable=False)
    fecha_asignacion = Column(TIMESTAMP, server_default=func.now())
    
    # Relaciones
    rol = relationship("Rol", back_populates="permisos")
    permiso = relationship("Permiso", back_populates="roles")