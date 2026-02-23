import bcrypt
from datetime import datetime, timedelta
from jose import jwt, JWTError
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from .config import settings
from . import models, schemas

# Funciones de hash con bcrypt directamente
def hash_password(password: str) -> str:
    """Hashea una contraseña usando bcrypt"""
    # Convertir a bytes y truncar a 72 bytes si es necesario
    password_bytes = password.encode('utf-8')
    if len(password_bytes) > 72:
        password_bytes = password_bytes[:72]
    # Generar salt y hashear
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)
    return hashed.decode('utf-8')

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verifica una contraseña usando bcrypt"""
    password_bytes = plain_password.encode('utf-8')
    if len(password_bytes) > 72:
        password_bytes = password_bytes[:72]
    try:
        return bcrypt.checkpw(password_bytes, hashed_password.encode('utf-8'))
    except:
        return False

# Mantener las mismas interfaces
hash = hash_password
verify = verify_password

# Funciones JWT
def jwt_token(data: dict):
    data["exp"] = datetime.utcnow() + timedelta(seconds=settings.JWT_EXPIRES_IN)
    return jwt.encode(data, settings.JWT_SECRET, "HS256")

def verify_token(token: str):
    try:
        payload = jwt.decode(token, settings.JWT_SECRET, algorithms=["HS256"])
        return payload
    except JWTError:
        return None

# Funciones de consulta
def get_user_by_email(db: Session, email: str):
    return db.query(models.Usuario).filter(models.Usuario.correo == email).first()

def get_user_by_id(db: Session, user_id: int):
    return db.query(models.Usuario).filter(models.Usuario.id == user_id).first()

def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Usuario).offset(skip).limit(limit).all()


# Funciones de usuario
def create_user(db: Session, user: schemas.UsuarioCreate):
    """Crear nuevo usuario"""
    # Verificar si el email ya existe
    db_user = get_user_by_email(db, user.correo)
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El correo ya está registrado"
        )
    
    # Crear nuevo usuario con contraseña hasheada
    hashed_password = hash(user.contraseña)
    db_user = models.Usuario(
        nombre=user.nombre,
        apellido=user.apellido,
        correo=user.correo,
        contraseña=hashed_password
    )
    
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def update_user(db: Session, user_id: int, user_update: schemas.UsuarioUpdate):
    """Actualizar usuario existente"""
    # Buscar el usuario
    db_user = get_user_by_id(db, user_id)
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )
    
    # Obtener solo los campos que se enviaron para actualizar
    update_data = user_update.dict(exclude_unset=True)
    
    # Si se actualiza la contraseña, hashearla
    if "contraseña" in update_data:
        update_data["contraseña"] = hash(update_data["contraseña"])
    
    # Si se actualiza el email, verificar que no exista ya
    if "correo" in update_data and update_data["correo"] != db_user.correo:
        existing_user = get_user_by_email(db, update_data["correo"])
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El correo electrónico ya está registrado"
            )
    
    # Actualizar los campos
    for key, value in update_data.items():
        setattr(db_user, key, value)
    
    # Guardar en la base de datos
    db.commit()
    db.refresh(db_user)
    return db_user

def delete_user(db: Session, user_id: int):
    db_user = get_user_by_id(db, user_id)
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )
    
    db.delete(db_user)
    db.commit()
    return {"message": "Usuario eliminado correctamente"}

def authenticate_user(db: Session, email: str, password: str):
    """Autenticar usuario para login"""
    user = get_user_by_email(db, email)
    if not user:
        return None
    if not verify(password, user.password_hash):
        return None
    return user

# Las demás funciones (update_user, delete_user) se mantienen igual...