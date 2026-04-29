
from fastapi import Depends

from app import repositories
from app.api.deps import get_current_user
from app.schemas.Conversations import ConversationCreate, PyObjectId
from app.models.Conversations import Conversations
from typing import List
from datetime import datetime, timezone
from beanie import PydanticObjectId
from app.repositories.repo_message import message
from app.repositories.repo_user import user
from app.repositories.repo_conversation import conversation

class ConversationService:
    
    async def create_conversation(self, conversation_in: ConversationCreate, current_user):
        """Tạo cuộc hội thoại mới (Chat 1-1 hoặc Nhóm)"""
        
        
        user_id_str = str(current_user.id)
        if user_id_str not in conversation_in.participants:
            conversation_in.participants.append(user_id_str)
            
        # Gọi xuống repo để lưu
        new_conv = await repositories.conversation.create(conversation_in)
        
        # ép ID về string
        return {
            "_id": str(new_conv.id),
            "isGroup": new_conv.isGroup,
            "title": new_conv.title,
            "participants": [str(p.ref.id) if hasattr(p, 'ref') else str(p) for p in new_conv.participants],
            "createdAt": new_conv.createdAt,
            "updatedAt": new_conv.updatedAt
        }

    async def read_conversations(self, current_user):
        """Lấy danh sách inbox của người dùng hiện tại"""
       
        conversations = await repositories.conversation.get_user_conversations(str(current_user.id))
        
        result = []
        for conv in conversations:
            conv_dict = {
                "_id": str(conv.id),
                "isGroup": conv.isGroup,
                "title": conv.title,
                "participants": [str(p.ref.id) if hasattr(p, 'ref') else str(p) for p in conv.participants],
                "createdAt": conv.createdAt,
                "updatedAt": conv.updatedAt,
                "last_message": conv.last_message
            }
            result.append(conv_dict)
            
        return result


conversation_service = ConversationService()