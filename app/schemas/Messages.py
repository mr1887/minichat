from pydantic import BaseModel, BeforeValidator, ConfigDict, Field
from datetime import datetime
from typing import Annotated, Optional

# Định nghĩa PyObjectId chuẩn để ép kiểu ObjectId thành str
PyObjectId = Annotated[str, BeforeValidator(str)]

class MessageBase(BaseModel):
    # Dùng PyObjectId ngay từ đầu để đồng bộ
    senderId: PyObjectId = Field(...)
    content: str = Field(..., max_length=500)
    type: str = Field(default="text")

class MessageCreate(MessageBase):
    conversationId: PyObjectId = Field(...)

class MessageResponse(BaseModel):
    
    id: PyObjectId = Field(alias="_id")
    conversationId: PyObjectId 
    senderId: PyObjectId 
    content: str
    type: str
    createdAt: datetime
    updatedAt: datetime

    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True,
        arbitrary_types_allowed=True 
    )