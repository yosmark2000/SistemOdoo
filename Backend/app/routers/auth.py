from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime
from typing import Any

from ..database import get_db
from ..core.security import verify_password, create_access_token
from ..core.dependencies import get_current_active_user
from ..models import Usuario
from ..schemas import LoginRequest, LoginResponse

router = APIRouter(prefix="/auth", tags=["Autenticación"])

@router.post("/login", response_model=LoginResponse)
def login(
    login_data: LoginRequest,
    db: Session = Depends(get_db)
) -> Any:
    """
    Endpoint para iniciar sesión
    - username: nombre de usuario o email
    - password: contraseña
    """
    # Buscar usuario por username o email
    user = db.query(Usuario).filter(
        (Usuario.username == login_data.username) | 
        (Usuario.email == login_data.username)
    ).first()
    
    if not user:
        return LoginResponse(
            success=False,
            message="Credenciales incorrectas"
        )
    
    if not user.activo:
        return LoginResponse(
            success=False,
            message="Usuario inactivo"
        )
    
    if not verify_password(login_data.password, user.password_hash):
        return LoginResponse(
            success=False,
            message="Credenciales incorrectas"
        )
    
    # Actualizar último acceso
    user.ultimo_acceso = datetime.now()
    db.commit()
    
    # Crear token
    token_data = {
        "sub": user.username,
        "user_id": user.id_usuario,
        "rol_id": user.id_rol,
        "email": user.email
    }
    token = create_access_token(token_data)
    
    # Preparar respuesta
    usuario_data = {
        "id_usuario": user.id_usuario,
        "username": user.username,
        "email": user.email,
        "rol_id": user.id_rol,
        "rol_nombre": user.rol.nombre_rol if user.rol else None
    }
    
    return LoginResponse(
        success=True,
        message="Login exitoso",
        token=token,
        usuario=usuario_data,
        rol=user.rol.nombre_rol if user.rol else None
    )

@router.post("/logout")
def logout(current_user: Usuario = Depends(get_current_active_user)):
    """
    Cerrar sesión (solo para invalidar token en frontend)
    """
    return {"success": True, "message": "Sesión cerrada"}

@router.get("/me")
def get_current_user_info(
    current_user: Usuario = Depends(get_current_active_user)
):
    """
    Obtener información del usuario actual
    """
    return {
        "id_usuario": current_user.id_usuario,
        "username": current_user.username,
        "email": current_user.email,
        "rol_id": current_user.id_rol,
        "rol_nombre": current_user.rol.nombre_rol if current_user.rol else None,
        "activo": current_user.activo
    }