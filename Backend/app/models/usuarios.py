from sqlalchemy import Column, Integer, String, Boolean, TIMESTAMP, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from ..database import Base

class Usuario(Base):
    __tablename__ = "usuarios"
    
    id_usuario = Column(Integer, primary_key=True, index=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    email = Column(String(100), unique=True, nullable=False, index=True)
    id_rol = Column(Integer, ForeignKey("roles.id_rol"), nullable=False)
    activo = Column(Boolean, default=True)
    fecha_creacion = Column(TIMESTAMP, server_default=func.now())
    ultimo_acceso = Column(TIMESTAMP, nullable=True)
    
    # Relaciones
    rol = relationship("Rol", back_populates="usuarios")
    empleado = relationship("Empleado", back_populates="usuario", uselist=False)
    notificaciones = relationship("Notificacion", back_populates="usuario", cascade="all, delete-orphan")