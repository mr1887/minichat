from beanie import Document, Link, PydanticObjectId 
from pydantic import BaseModel, Field
from typing import List, Optional, TYPE_CHECKING
from datetime import datetime, timezone 
if  TYPE_CHECKING:
     from app.models.User import User
class lastMessage(BaseModel):
    messageId : str = Field(..., description = "ID của tin nhắn cuối cùng trong cuộc trò chuyện, liên kết đến Messages")
    senderId : str = Field(..., description = "ID của người gửi tin nhắn cuối cùng, liên kết đến User")
    content : str = Field(..., description = "Nội dung của tin nhắn cuối cùng trong cuộc trò chuyện")
    type: str = Field(default = "text", description ="Loại tin nhắn: ảnh, file, chữ")
    createdAt: datetime = Field(default_factory=lambda: datetime.now(timezone.utc), description = "Thời gian tạo của tin nhắn cuối cùng trong cuộc trò chuyện")

class Conversations(Document):

    id: Optional[PydanticObjectId] = Field(None, description="MongoDB _id")
    isGroup: bool = Field(default=False)
    title : Optional[str] = Field(None, max_length=100)
    participants : List[PydanticObjectId] = Field(default_factory=list) # danh sách ID người tham gia, liên kết đến User
    createdAt : datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updatedAt : datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    last_message : Optional[lastMessage] = Field(None, description = "Thông tin về tin nhắn cuối cùng trong cuộc trò chuyện")
    # Trường last_message là tùy chọn, có thể chứa nội dung của tin nhắn cuối cùng trong cuộc trò chuyện, giúp hiển thị thông tin nhanh về cuộc trò chuyện khi liệt kê các cuộc trò chuyện
    
    class Settings:
        name = 'conversations'
        # Thiết lập tên collection trong MongoDB là 'conversations'
        def __str__(self):
            return f"Conversation(id={self.id}, isGroup={self.isGroup}, title={self.title})"
    

