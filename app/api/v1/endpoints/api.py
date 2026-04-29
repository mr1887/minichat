from fastapi import APIRouter
from app.api.v1.endpoints import auth, conversations, message, websocket

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_router.include_router(conversations.router, prefix="/conversations", tags=["Conversations"])
api_router.include_router(message.router, prefix="/messages", tags=["Messages"])
api_router.include_router(websocket.router, prefix="/ws", tags=["Websocket"])