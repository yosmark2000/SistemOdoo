#!/usr/bin/env python
"""
Script para ejecutar el servidor de desarrollo
"""

import uvicorn
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

if __name__ == "__main__":
    host = os.getenv("HOST", "127.0.0.1")
    port = int(os.getenv("PORT", "8000"))
    reload = os.getenv("RELOAD", "True").lower() == "true"
    
    print("=" * 50)
    print("🚀 Iniciando Consultorio Dental API")
    print("=" * 50)
    print(f"📍 Host: {host}")
    print(f"🔌 Puerto: {port}")
    print(f"📚 Docs: http://{host}:{port}/api/docs")
    print("=" * 50)
    
    uvicorn.run(
        "app.main:app",
        host=host,
        port=port,
        reload=reload,
        log_level="info"
    )
