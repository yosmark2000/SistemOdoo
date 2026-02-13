from pydantic import BaseModel # pyright: ignore[reportMissingImports]
from dotenv import load_dotenv # pyright: ignore[reportMissingImports]
import os

load_dotenv()

class Settings(BaseModel):
    # Servidor
    PORT: int = int(os.getenv("PORT", 3000))
    ENV: str = os.getenv("NODE_ENV", "development")
    
    # Base de datos - TU BD EXISTENTE
    DB_USER: str = os.getenv("DB_USER")
    DB_PASSWORD: str = os.getenv("DB_PASSWORD")
    DB_HOST: str = os.getenv("DB_HOST", "localhost")
    DB_PORT: int = int(os.getenv("DB_PORT", 5432))
    DB_NAME: str = os.getenv("DB_NAME")
    
    # JWT
    JWT_SECRET: str = os.getenv("JWT_SECRET")
    JWT_EXPIRES_IN: int = int(os.getenv("JWT_EXPIRES_IN", 28800))

    class Config:
        env_files = ".env"
        
settings = Settings()