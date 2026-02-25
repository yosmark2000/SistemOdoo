from .auth import router as auth_router
from .usuarios import router as usuarios_router
from .roles import router as roles_router
from .empleados import router as empleados_router
from .permisos import router as permisos_router
from .pacientes import router as pacientes_router
from .solicitudes import router as solicitudes_router
from .notificaciones import router as notificaciones_router
from .servicios import router as servicios_router
from .citas import router as citas_router
from .historial import router as historias_router
from .tratamientos import router as tratamientos_router
from .pagos import router as pagos_router
from .reportes import router as reportes_router
from .dashboard import router as dashboard_router

__all__ = [
    'auth_router', 'usuarios_router', 'roles_router', 'empleados_router',
    'permisos_router', 'pacientes_router', 'solicitudes_router',
    'notificaciones_router', 'servicios_router', 'citas_router',
    'historias_router', 'tratamientos_router', 'pagos_router',
    'reportes_router', 'dashboard_router'
]