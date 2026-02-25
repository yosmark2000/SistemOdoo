from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from jose import JWTError
from typing import Optional

from ..database import get_db
from ..models import Usuario
from .security import decode_token

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login", auto_error=False)

async def get_current_user(
    token: Optional[str] = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
) -> Optional[Usuario]:
    """Obtiene el usuario actual a partir del token JWT"""
    if not token:
        return None
    
    payload = decode_token(token)
    if not payload:
        return None
    
    user_id = payload.get("user_id")
    if not user_id:
        return None
    
    user = db.query(Usuario).filter(
        Usuario.id_usuario == user_id,
        Usuario.activo == True
    ).first()
    
    return user

async def get_current_active_user(
    current_user: Optional[Usuario] = Depends(get_current_user)
) -> Usuario:
    """Obtiene el usuario actual activo o lanza excepción"""
    if not current_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="No autenticado",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return current_user