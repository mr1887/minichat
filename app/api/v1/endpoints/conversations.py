from fastapi import APIRouter, Depends
from app.api.deps import get_current_user
from app.schemas.Conversations import ConversationCreate
from app.services.conversation_service import conversation_service # Import instance (viết thường)

router = APIRouter()

@router.post("/")
async def create_conversation(
    conversation_in: ConversationCreate, 
    current_user = Depends(get_current_user) 
):
    
    return await conversation_service.create_conversation(conversation_in, current_user)

@router.get("/")
async def get_my_conversations(
    current_user = Depends(get_current_user) 
):
    
    return await conversation_service.read_conversations(current_user)