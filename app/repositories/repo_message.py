from datetime import datetime,timezone 
from typing import List

from beanie import PydanticObjectId
from app.models.Messages import Messages
from app.schemas.Messages import MessageCreate

class REPOMessage:

    async def create(self, obj_in: MessageCreate) :
        new_msg = Messages(
        conversationId=PydanticObjectId(obj_in["conversationId"]), 
        senderId=PydanticObjectId(obj_in["senderId"]),
        content=obj_in["content"],
        type=obj_in["type"],
        createdAt=obj_in.get("createdAt", datetime.now(timezone.utc))
        )
        return await new_msg.insert()
        

    async def get_by_conversation(self, conversationId: str, limit: int = 50) -> List[Messages]:
        """Lấy danh sách tin nhắn mới nhất của một cuộc hội thoại"""
        return await Messages.find(
        # So sánh trực tiếp với ID của Link
        {"conversationId.$id": PydanticObjectId(conversationId)} 
            ).sort("-createdAt").limit(limit).to_list()

message = REPOMessage()