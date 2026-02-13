from sqlalchemy import Column, Integer, String, DateTime # type: ignore
from sqlalchemy.sql import func # type: ignore
from .database import Base

class Usuario(Base):
    __tablename__ = "personal"  # ⚠️ CAMBIA AL NOMBRE DE TU TABLA
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    password = Column(String)
    nombre = Column(String)
    rol = Column(String, default="dentista")
    created_at = Column(DateTime(timezone=True), server_default=func.now())