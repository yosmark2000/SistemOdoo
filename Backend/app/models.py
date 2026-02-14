from sqlalchemy import Column, Integer, String, DateTime # type: ignore
from sqlalchemy.sql import func # type: ignore
from .database import Base

class Usuario(Base):
    __tablename__ = "usuarios" 
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)      
    apellido = Column(String(100), nullable=False)    
    correo = Column(String(255), unique=True, nullable=False)  
    contraseña = Column(String(255), nullable=False) 