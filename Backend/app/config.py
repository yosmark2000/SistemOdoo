from pydantic_settings import BaseSettings
from dotenv import load_dotenv
import os

load_dotenv()

class Settings(BaseSettings):
    # Base de datos
    DB_USER: str = os.getenv("DB_USER", "root")
    DB_PASSWORD: str = os.getenv("DB_PASSWORD", "")
    DB_HOST: str = os.getenv("DB_HOST", "localhost")
    DB_NAME: str = os.getenv("DB_NAME", "sistemaodo")
    DB_PORT: str = os.getenv("DB_PORT", "3306")
    
    # JWT
    JWT_SECRET: str = os.getenv("JWT_SECRET", "tu_secreto_super_seguro_cambiame_en_produccion")
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRES_IN: int = int(os.getenv("JWT_EXPIRES_IN", "3600"))  # 1 hora
    
    # API
    API_V1_PREFIX: str = "/api/v1"
    PROJECT_NAME: str = "Consultorio Dental API"
    PROJECT_DESCRIPTION: str = "API para gestión de consultorio dental Dr. Arango"
    VERSION: str = "1.0.0"
    
    @property
    def DATABASE_URL(self) -> str:
        return f"mysql+mysqlconnector://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

settings = Settings()