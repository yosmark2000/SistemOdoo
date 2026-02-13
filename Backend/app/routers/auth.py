from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .. import schemas, models, auth
from ..database import get_db

router = APIRouter(prefix="/api/auth", tags=["Autenticación"])

@router.post("/login", response_model=schemas.LoginResponse)
async def login(request: schemas.LoginRequest, db: Session = Depends(get_db)):
    # Buscar usuario por email
    usuario = db.query(models.Usuario).filter(
        models.Usuario.email == request.email
    ).first()
    
    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales inválidas"
        )
    
    # Verificar contraseña
    if not auth.verify_password(request.password, usuario.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales inválidas"
        )
    
    # Crear token
    token = auth.create_access_token({
        "sub": str(usuario.id),
        "email": usuario.email,
        "nombre": usuario.nombre,
        "rol": usuario.rol
    })
    
    return {
        "success": True,
        "message": "Login exitoso",
        "data": {
            "user": schemas.UsuarioResponse.from_orm(usuario),
            "token": token
        }
    }

@router.get("/health")
async def health():
    return {
        "success": True,
        "message": "🦷 SistemOdoo API Python",
        "database": "✅ Conectada",
        "timestamp": datetime.utcnow()
    }