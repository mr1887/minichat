# gom các models vào 1 file để dễ quản lý
# ví dụ: app/models/__init__.py
from .User import User
from .Messages import Messages
from .Conversations import Conversations
from .Presences import Presences
# Luôn để dòng này ở cuối cùng sát lề trái
User.model_rebuild() # Beanie yêu cầu phải gọi model_rebuild() sau khi định nghĩa tất cả các model để đảm bảo rằng các liên kết giữa các model được thiết lập chính xác. Nếu không gọi model_rebuild(), Beanie có thể không nhận ra các liên kết giữa các model, dẫn đến lỗi khi truy vấn hoặc thao tác với cơ sở dữ liệu.
Conversations.model_rebuild()
Messages.model_rebuild()
Presences.model_rebuild()
all_models = [User, Conversations, Messages, Presences]
__all__ = [model.__name__ for model in all_models]
