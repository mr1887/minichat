
from fastapi import Depends, HTTPException, Response
from app.models.Conversations import lastMessage
from beanie import PydanticObjectId
from datetime import datetime, timezone
from app.repositories.repo_message import message as message_repo
from app.repositories.repo_conversation import conversation as conversation_repo


class MessageService:
    async def send_message(self, conversation_id: str, sender_id: str, content: str, msg_type: str):
        #Kiểm tra sự tồn tại của cuộc hội thoại 
        conv = await conversation_repo.get_by_id(conversation_id)
        if not conv: raise HTTPException(status_code=404, detail="Conversation not found")

        # Chuẩn bị dữ liệu tin nhắn (Để string thô, để Repo ép kiểu ID)
        msg_dict = {
            "conversationId": conversation_id,
            "senderId": sender_id,
            "content": content,
            "type": msg_type,
            "createdAt": datetime.now(timezone.utc)
        }
        
        # Gọi Repo tạo tin nhắn
        new_msg = await message_repo.create(msg_dict)

        
        # Đảm bảo dùng new_msg.id vừa được tạo từ DB
        last_msg_obj = lastMessage(
            messageId=str(new_msg.id),
            senderId=sender_id,
            content=content,
            type=msg_type,
            createdAt=datetime.now(timezone.utc)
        )

        # Cập nhật thông tin tin nhắn cuối cùng vào cuộc hội thoại
        await conversation_repo.update_fields(
            conversation_id, 
            {
                "last_message": last_msg_obj,
                "updatedAt": datetime.now(timezone.utc)
            }
        )

        return new_msg
message_service = MessageService()