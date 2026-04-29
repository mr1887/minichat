from .User import UserCreate, UserResponse, UserLogin, UserUpdate
from .Conversations import ConversationCreate, ConversationResponse
from .Messages import MessageCreate, MessageResponse
from .Presences import PresenceResponse

# Bạn có thể liệt kê tất cả các class muốn dùng ở đây
__all__ = [
    "UserCreate",
    "UserResponse",
    "UserLogin",
    "UserUpdate",
    "ConversationCreate",
    "ConversationResponse",
    "MessageCreate",
    "MessageResponse",
    "PresenceResponse",
]