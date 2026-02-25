from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .config import settings
from .routers import (
    auth_router, usuarios_router, roles_router, pacientes_router,
    solicitudes_router, citas_router, servicios_router,
    tratamientos_router, pagos_router, notificaciones_router,
    reportes_router, dashboard_router
)

# Crear tablas en la base de datos (solo desarrollo)
# En producción usar migraciones (Alembic)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.PROJECT_NAME,
    description=settings.PROJECT_DESCRIPTION,
    version=settings.VERSION,
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json"
)

# Configuración CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:5174", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers
api_prefix = settings.API_V1_PREFIX
app.include_router(auth_router, prefix=api_prefix)
app.include_router(usuarios_router, prefix=api_prefix)
app.include_router(roles_router, prefix=api_prefix)
app.include_router(pacientes_router, prefix=api_prefix)
app.include_router(solicitudes_router, prefix=api_prefix)
app.include_router(citas_router, prefix=api_prefix)
app.include_router(servicios_router, prefix=api_prefix)
app.include_router(tratamientos_router, prefix=api_prefix)
app.include_router(pagos_router, prefix=api_prefix)
app.include_router(notificaciones_router, prefix=api_prefix)
app.include_router(reportes_router, prefix=api_prefix)
app.include_router(dashboard_router, prefix=api_prefix)

@app.get("/")
def root():
    return {
        "message": "Consultorio Dental API",
        "version": settings.VERSION,
        "docs": "/api/docs",
        "redoc": "/api/redoc"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy", "database": "connected"}