from fastapi import FastAPI # pyright: ignore[reportMissingImports]
from fastapi.middleware.cors import CORSMiddleware # pyright: ignore[reportMissingImports]
from .routers import auth, usuarios  # 👈 IMPORTAR USUARIOS
from .database import engine
from . import models
from .routers import auth, usuarios, roles, pacientes, citas, tratamientos, historial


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
    allow_origins=["http://localhost:5173", "http://localhost:5174", "http://localhost:3000"],  # Añadí puerto común React
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rutas
app.include_router(auth.router)        # /api/auth/*
app.include_router(usuarios.router)# 👈 /api/usuarios/*

# Incluir todos los routers
app.include_router(roles.router, prefix="/api/roles", tags=["roles"])
app.include_router(pacientes.router, prefix="/api/pacientes", tags=["pacientes"])
app.include_router(citas.router, prefix="/api/citas", tags=["citas"])
app.include_router(tratamientos.router, prefix="/api/tratamientos", tags=["tratamientos"])
app.include_router(historial.router, prefix="/api/historial", tags=["historial"])

@app.get("/")
async def root():
    return {
        "message": "🦷 SistemOdoo API Python",
        "docs": "/docs",
        "redoc": "/redoc",
        "endpoints": {
            "auth": "/api/auth",
            "usuarios": "/api/usuarios"
        }
    }