from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text, DECIMAL, Date, CHAR, CheckConstraint, UniqueConstraint
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from .database import Base

class Rol(Base):
    __tablename__ = "roles"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(50), unique=True, nullable=False)
    descripcion = Column(String(255))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relaciones
    usuarios = relationship("Usuario", back_populates="rol")

class Usuario(Base):
    __tablename__ = "usuarios"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(100), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    rol_id = Column(Integer, ForeignKey("roles.id"), nullable=False)
    activo = Column(Boolean, default=True)
    ultimo_acceso = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relaciones
    rol = relationship("Rol", back_populates="usuarios")
    paciente = relationship("Paciente", back_populates="usuario", uselist=False)

class Paciente(Base):
    __tablename__ = "pacientes"
    
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id", ondelete="SET NULL"), unique=True)
    numero_identificacion = Column(String(20), unique=True, nullable=False)
    tipo_identificacion = Column(String(20), default="CC")
    nombre = Column(String(100), nullable=False)
    apellido = Column(String(100), nullable=False)
    genero = Column(CHAR(1), CheckConstraint("genero IN ('M', 'F', 'O')"))
    fecha_nacimiento = Column(Date, nullable=False)
    telefono = Column(String(20))
    direccion = Column(Text)
    ciudad = Column(String(100))
    ocupacion = Column(String(100))
    eps = Column(String(100))
    alergias = Column(Text)
    observaciones = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relaciones
    usuario = relationship("Usuario", back_populates="paciente")
    citas = relationship("Cita", back_populates="paciente", cascade="all, delete-orphan")

class Cita(Base):
    __tablename__ = "citas"
    
    id = Column(Integer, primary_key=True, index=True)
    paciente_id = Column(Integer, ForeignKey("pacientes.id", ondelete="CASCADE"), nullable=False)
    fecha_hora = Column(DateTime(timezone=True), nullable=False, unique=True)
    duracion_minutos = Column(Integer, default=30)
    motivo = Column(Text)
    estado = Column(String(20), default="PENDIENTE")
    notas_secretaria = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relaciones
    paciente = relationship("Paciente", back_populates="citas")
    tratamiento = relationship("Tratamiento", back_populates="cita", uselist=False, cascade="all, delete-orphan")

class Tratamiento(Base):
    __tablename__ = "tratamientos"
    
    id = Column(Integer, primary_key=True, index=True)
    cita_id = Column(Integer, ForeignKey("citas.id", ondelete="RESTRICT"), unique=True, nullable=False)
    paciente_id = Column(Integer, ForeignKey("pacientes.id", ondelete="CASCADE"), nullable=False)
    fecha_registro = Column(DateTime(timezone=True), server_default=func.now())
    descripcion = Column(Text, nullable=False)
    diagnostico = Column(Text)
    monto_cobrado = Column(DECIMAL(10, 2), nullable=False)
    observaciones = Column(Text)
    diente = Column(String(10))
    cuadrante = Column(String(5))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relaciones
    cita = relationship("Cita", back_populates="tratamiento")
    paciente = relationship("Paciente")