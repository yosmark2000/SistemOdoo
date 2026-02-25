from sqlalchemy import Column, Integer, String, TIMESTAMP, Date, Text, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from ..database import Base

class Reporte(Base):
    __tablename__ = "reportes"
    
    id_reporte = Column(Integer, primary_key=True, index=True, autoincrement=True)
    id_empleado = Column(Integer, ForeignKey("empleados.id_empleado"), nullable=False)
    tipo_reporte = Column(String(50), nullable=False)
    fecha_generacion = Column(TIMESTAMP, server_default=func.now())
    fecha_inicio = Column(Date)
    fecha_fin = Column(Date)
    datos_json = Column(Text)  # Almacenar JSON string
    
    # Relaciones
    empleado = relationship("Empleado", back_populates="reportes")