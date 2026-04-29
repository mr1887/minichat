from typing import List, Optional
from datetime import datetime, timezone

from beanie import Link, PydanticObjectId
from app.models.Conversations import Conversations, lastMessage
from app.schemas import User
from app.schemas.Conversations import ConversationCreate, PyObjectId

class REPOConversation:
    async def update_fields(self, conversation_id: str, update_data: dict):
        # Chuyển string id sang ObjectId của MongoDB
        obj_id = PydanticObjectId(conversation_id)
        
        # Tìm cuộc hội thoại theo ID
        conv = await Conversations.get(obj_id)
        
        if conv:
            
            await conv.update({"$set": update_data})
            return conv
        return None
    
    async def create(self, obj_in: ConversationCreate) -> Conversations:
        """
        Tạo một cuộc hội thoại mới. 
        
        """
        participant_ids = [PyObjectId(p_id) for p_id in obj_in.participants]
        db_obj = Conversations(
            isGroup=obj_in.isGroup,
            title=obj_in.title,
            participants=participant_ids, # Beanie sẽ tự xử lý Link nếu truyền ID
            createdAt=datetime.now(timezone.utc),
            updatedAt=datetime.now(timezone.utc)
        )
        await db_obj.insert()
        return db_obj

    async def get_user_conversations(self, user_id: str) -> List[Conversations]:
        """
        Lấy danh sách các cuộc trò chuyện mà User tham gia.
        Sắp xếp theo thời gian cập nhật mới nhất (updatedAt).
        """
        
        return await Conversations.find(
        Conversations.participants == PydanticObjectId(user_id)
            ).sort("-updatedAt").to_list()

    async def update_last_message(
        self, 
        conversationId: str, 
        messageId: str, 
        senderId: str, 
        content: str, 
        msg_type: str = "text"
    ):
        """
        Cập nhật thông tin tin nhắn cuối cùng vào cuộc hội thoại.
        Đồng thời cập nhật updatedAt để đẩy hội thoại lên đầu danh sách.
        """
        last_msg_data = lastMessage(
            messageId=messageId,
            senderId=senderId,
            content=content,
            type=msg_type,
            createdAt=datetime.now(timezone.utc)
        )
        
        conversation = await Conversations.get(PyObjectId(conversationId))
        if conversation:
            await conversation.set({
                Conversations.last_message: last_msg_data,
                Conversations.updatedAt: datetime.now(timezone.utc)
            })

conversation = REPOConversation()