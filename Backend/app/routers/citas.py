from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/api/citas", tags=["citas"])

@router.get("/", response_model=List[schemas.CitaResponse])
def listar_citas(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    citas = db.query(models.Cita).offset(skip).limit(limit).all()
    return citas