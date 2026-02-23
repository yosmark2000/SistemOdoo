from pydantic import BaseModel, EmailStr, ConfigDict
from datetime import datetime, date
from typing import Optional, List
from decimal import Decimal

# ==================== ROLES ====================
class RolBase(BaseModel):
    nombre: str
    descripcion: Optional[str] = None

class RolCreate(RolBase):
    pass

class RolResponse(RolBase):
    id: int
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)

# ==================== USUARIOS ====================
class UsuarioBase(BaseModel):
    email: EmailStr
    rol_id: int
    activo: bool = True

class UsuarioCreate(UsuarioBase):
    password: str

class UsuarioUpdate(BaseModel):
    email: Optional[EmailStr] = None
    password: Optional[str] = None
    rol_id: Optional[int] = None
    activo: Optional[bool] = None

class UsuarioResponse(UsuarioBase):
    id: int
    ultimo_acceso: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)

# ==================== PACIENTES ====================
class PacienteBase(BaseModel):
    numero_identificacion: str
    tipo_identificacion: str = "CC"
    nombre: str
    apellido: str
    genero: Optional[str] = None
    fecha_nacimiento: date
    telefono: Optional[str] = None
    direccion: Optional[str] = None
    ciudad: Optional[str] = None
    ocupacion: Optional[str] = None
    eps: Optional[str] = None
    alergias: Optional[str] = None
    observaciones: Optional[str] = None

class PacienteCreate(PacienteBase):
    usuario_id: Optional[int] = None
    email: Optional[EmailStr] = None  # Si se quiere crear usuario automáticamente

class PacienteUpdate(BaseModel):
    numero_identificacion: Optional[str] = None
    tipo_identificacion: Optional[str] = None
    nombre: Optional[str] = None
    apellido: Optional[str] = None
    genero: Optional[str] = None
    fecha_nacimiento: Optional[date] = None
    telefono: Optional[str] = None
    direccion: Optional[str] = None
    ciudad: Optional[str] = None
    ocupacion: Optional[str] = None
    eps: Optional[str] = None
    alergias: Optional[str] = None
    observaciones: Optional[str] = None

class PacienteResponse(PacienteBase):
    id: int
    usuario_id: Optional[int] = None
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)

# ==================== CITAS ====================
class CitaBase(BaseModel):
    paciente_id: int
    fecha_hora: datetime
    duracion_minutos: int = 30
    motivo: Optional[str] = None
    estado: str = "PENDIENTE"
    notas_secretaria: Optional[str] = None

class CitaCreate(CitaBase):
    pass

class CitaUpdate(BaseModel):
    fecha_hora: Optional[datetime] = None
    duracion_minutos: Optional[int] = None
    motivo: Optional[str] = None
    estado: Optional[str] = None
    notas_secretaria: Optional[str] = None

class CitaResponse(CitaBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)

# ==================== TRATAMIENTOS ====================
class TratamientoBase(BaseModel):
    cita_id: int
    descripcion: str
    monto_cobrado: Decimal
    diagnostico: Optional[str] = None
    observaciones: Optional[str] = None
    diente: Optional[str] = None
    cuadrante: Optional[str] = None

class TratamientoCreate(TratamientoBase):
    pass

class TratamientoUpdate(BaseModel):
    descripcion: Optional[str] = None
    diagnostico: Optional[str] = None
    monto_cobrado: Optional[Decimal] = None
    observaciones: Optional[str] = None
    diente: Optional[str] = None
    cuadrante: Optional[str] = None

class TratamientoResponse(TratamientoBase):
    id: int
    paciente_id: int
    fecha_registro: datetime
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)

# ==================== HISTORIAL CLÍNICO ====================
class HistorialClinicoItem(BaseModel):
    paciente_id: int
    nombre_completo_paciente: str
    tratamiento_id: int
    fecha_atencion: datetime
    tratamiento: str
    diagnostico: Optional[str] = None
    monto_cobrado: Decimal
    observaciones: Optional[str] = None
    fecha_cita: datetime
    
    model_config = ConfigDict(from_attributes=True)

# ==================== AUTENTICACIÓN ====================
class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class LoginResponse(BaseModel):
    success: bool
    message: str
    token: Optional[str] = None
    usuario: Optional[UsuarioResponse] = None