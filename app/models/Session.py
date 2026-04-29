from beanie import Document, Indexed
from datetime import datetime, timedelta
from pydantic import BaseModel, Field

class Session(Document):
    session_id: Indexed(str, unique= True) = Field(..., description="ID của session, được sử dụng để xác định phiên làm việc của người dùng. Trường này được đánh dấu là unique để đảm bảo rằng mỗi session_id là duy nhất trong cơ sở dữ liệu.") # type: ignore
    user_id: str
    expire_at: datetime = Field(default_factory=lambda: datetime.utcnow() + timedelta(days=7)) # lưu trữ thời điểm hết hạn của session

    class Settings:
        name = "sessions" 