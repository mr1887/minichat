from datetime import timedelta
from datetime import datetime
from typing import Any, Optional, Union # loại Union: có thể là một trong nhiều loại

from passlib.context import CryptContext
from app.core.config import Settings
import secrets

settings = Settings()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto") 

def generate_session_id() -> str:
    # hàm này tạo một session ID 
    return secrets.token_urlsafe(32) 

def verify_password(plain_password: str, hashed_password: str) -> bool:
    # so sánh mật khẩu gốc
   return pwd_context.verify(plain_password, hashed_password)
def get_password_hash(password: str) -> str:
    # tạo hash cho mật khẩu 
    return pwd_context.hash(password)