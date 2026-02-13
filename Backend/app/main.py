from fastapi import FastAPI # pyright: ignore[reportMissingImports]
from fastapi.middleware.cors import CORSMiddleware # pyright: ignore[reportMissingImports]
from .routers import auth
from .database import engine
from . import models

# Crear tablas (si no existen)
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="🦷 SistemOdoo API",
    description="Backend para Clínica Odontológica",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:5174"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rutas
app.include_router(auth.router)

@app.get("/")
async def root():
    return {
        "message": "🦷 SistemOdoo API Python",
        "docs": "/docs",
        "redoc": "/redoc"
    }