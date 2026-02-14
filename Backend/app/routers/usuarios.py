from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from ..database import get_db
from .. import auth, schemas

router = APIRouter(prefix="/api/usuarios", tags=["usuarios"])

@router.post("/", response_model=schemas.UsuarioResponse)
def crear_usuario(usuario: schemas.UsuarioCreate, db: Session = Depends(get_db)):
    """Crear nuevo usuario"""
    return auth.create_user(db, usuario)

@router.get("/", response_model=List[schemas.UsuarioResponse])
def listar_usuarios(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Listar todos los usuarios"""
    return auth.get_users(db, skip=skip, limit=limit)

@router.get("/{user_id}", response_model=schemas.UsuarioResponse)
def obtener_usuario(user_id: int, db: Session = Depends(get_db)):
    """Obtener usuario por ID"""
    user = auth.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return user

@router.put("/{user_id}", response_model=schemas.UsuarioResponse)
def actualizar_usuario(
    user_id: int, 
    usuario: schemas.UsuarioUpdate, 
    db: Session = Depends(get_db)
):
    """Actualizar usuario"""
    return auth.update_user(db, user_id, usuario)

@router.delete("/{user_id}")
def eliminar_usuario(user_id: int, db: Session = Depends(get_db)):
    """Eliminar usuario"""
    return auth.delete_user(db, user_id)