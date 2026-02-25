#!/usr/bin/env python
"""
Script para ejecutar el servidor de desarrollo del backend
"""

import uvicorn
import sys
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

def check_dependencies():
    """Verifica que las dependencias necesarias estén instaladas"""
    try:
        import fastapi
        import sqlalchemy
        import mysql.connector
        print("✅ Dependencias verificadas correctamente")
        return True
    except ImportError as e:
        print(f"❌ Error: Falta una dependencia: {e}")
        print("   Ejecuta: pip install -r requirements.txt")
        return False

def main():
    """Función principal"""
    print("=" * 60)
    print("🦷 CONSULTORIO DENTAL API - BACKEND")
    print("=" * 60)
    
    # Verificar dependencias
    if not check_dependencies():
        sys.exit(1)
    
    # Configuración
    host = os.getenv("HOST", "127.0.0.1")
    port = int(os.getenv("PORT", "8000"))
    reload_mode = os.getenv("RELOAD", "True").lower() == "true"
    
    print(f"\n📡 Configuración del servidor:")
    print(f"   • Host: {host}")
    print(f"   • Puerto: {port}")
    print(f"   • Auto-reload: {reload_mode}")
    print(f"\n📚 Documentación disponible en:")
    print(f"   • Swagger UI: http://{host}:{port}/api/docs")
    print(f"   • ReDoc: http://{host}:{port}/api/redoc")
    print(f"\n🚀 Iniciando servidor...\n")
    
    try:
        # Ejecutar servidor
        uvicorn.run(
            "app.main:app",
            host=host,
            port=port,
            reload=reload_mode,
            log_level=os.getenv("LOG_LEVEL", "info"),
            workers=1
        )
    except KeyboardInterrupt:
        print("\n\n👋 Servidor detenido por el usuario")
    except Exception as e:
        print(f"\n❌ Error al iniciar el servidor: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()