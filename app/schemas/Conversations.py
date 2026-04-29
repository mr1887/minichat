from beanie import PydanticObjectId

import app.models.Conversations
from pydantic import BaseModel, BeforeValidator, ConfigDict, Field
from typing import Annotated, List, Optional, TYPE_CHECKING
from datetime import datetime, timezone

class LastMessage(BaseModel):
    messageID : str = Field(..., description = "ID của tin nhắn cuối cùng trong cuộc trò chuyện, liên kết đến Messages")
    senderID : str = Field(..., description = "ID của người gửi tin nhắn cuối cùng, liên kết đến User")
    content : str = Field(..., description = "Nội dung của tin nhắn cuối cùng trong cuộc trò chuyện")
    type: str = Field(default = "text", description ="Loại tin nhắn: ảnh, file, chữ")
    createdAt: datetime = Field(default_factory=datetime.now(timezone.utc), description = "Thời gian tạo của tin nhắn cuối cùng trong cuộc trò chuyện")
    model_config = ConfigDict(
        from_attributes=True,     
        populate_by_name=True,     # Cho phép đọc cả 'id' và '_id'
        arbitrary_types_allowed=True # Cho phép các kiểu dữ liệu như ObjectId
    )
      
class ConversationBase(BaseModel):
    isGroup: bool = Field(default=False)
    title : Optional[str] = Field(None, max_length=100)

class ConversationCreate(ConversationBase):
    participants: List[str] = Field(default_factory=list, description = "Danh sách ID của người dùng tham gia cuộc trò chuyện")


PyObjectId = Annotated[str, BeforeValidator(str)]
class ConversationResponse(ConversationBase):
    
    id: str = Field(alias="_id")
    title: Optional[str] = Field(None, max_length=100)
    participants: List[PyObjectId]
    createdAt: datetime
    updatedAt: datetime
    last_message : Optional[LastMessage] = Field(None, description = "Thông tin về tin nhắn cuối cùng trong cuộc trò chuyện")
    model_config = ConfigDict(
        from_attributes=True,      # Thay thế cho class Config cũ (from_orm)
        populate_by_name=True,     # Cho phép đọc cả 'id' và '_id'
        arbitrary_types_allowed=True # Cho phép các kiểu dữ liệu như ObjectId
    )
      