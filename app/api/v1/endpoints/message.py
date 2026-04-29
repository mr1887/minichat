from fastapi import APIRouter, Depends, HTTPException
from typing import List
from app import repositories
from app.schemas.Messages import MessageCreate, MessageResponse
from app.api.deps import get_current_user
from app.services.message_service import message_service
from app.repositories.repo_conversation import conversation

router = APIRouter()

router.get("/{conversationId}", response_model=List[MessageResponse])
async def read_messages(
    conversationId: str, 
    current_user = Depends(get_current_user)
):
    """Lấy lịch sử tin nhắn"""
    from app.repositories.repo_message import message
    return await message.get_by_conversation(conversationId)

@router.post("/", response_model=MessageResponse)
async def send_message(message_in: MessageCreate, current_user = Depends(get_current_user)):
    """Gửi tin nhắn mới"""
    
    new_msg = await message_service.send_message(
        conversation_id=message_in.conversationId,
        sender_id=str(current_user.id),
        content=message_in.content,
        msg_type=message_in.type
    )
    
    return new_msg
        