from beanie import Document, Link
from pydantic import Field
from typing import TYPE_CHECKING, Optional,List
from datetime import datetime, timezone
if TYPE_CHECKING: # Để tránh lỗi ImportError do vòng lặp 
    from app.models.User import User
class Presences(Document):
    id: str = Field(default=None, primary_key=True)
    userId: Link["User"] = Field(...)
    isOnline : bool = Field(default=False)
    lastActiveAt: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Settings:
        name = 'presences'