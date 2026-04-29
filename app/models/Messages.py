from __future__ import annotations
from beanie import Document, Link 
from pydantic import Field
from typing import TYPE_CHECKING, Optional,List
from datetime import datetime, timezone 

if TYPE_CHECKING: # Để tránh lỗi ImportError do vòng lặp 
    from app.models.User import User
    from app.models.Conversations import Conversations
class Messages(Document):
   
    
    conversationId: Link["Conversations"] = Field(..., description = "ID của cuộc trò chuyện, liên kết đến Conversations") 
    senderId: Link["User"] = Field(..., description = "ID của người gửi, liên kết đến User") 
    content: str = Field(..., max_length=500)
    type : str = Field(default = "text", description ="Loại tin nhắn: ảnh, file, chữ")
    createdAt: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updatedAt: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Settings:
        name = 'messages'

