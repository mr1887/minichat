from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    # Cấu hình chung
    PROJECT_NAME: str = "FastAPI Webchat"
    API_V1_STR: str = "/api/v1"

    # Security
    ALGORITHM: str = "HS256"
    ACCESS_MINUTES: int = 60 * 24 * 30  # 30 ngày
    
    # Cấu hình MongoDB
    MONGODB_URL: str = "mongodb://localhost:27017"
    
   
    class Config:
        case_sensitive = True
        env_file = ".myenv" # Tự động nạp biến từ file .env nếu có

settings = Settings()
