from datetime import datetime, timezone

from app.models.Session import Session
from app.core.security import generate_session_id

class REPOSession:
    async def create(self, user_id: str) -> Session:
        # tạo session mới khi user đăng nhập thành công bằng cách tạo một session ID mới và lưu thông tin session vào cơ sở dữ liệu. Hàm này sẽ trả về đối tượng Session đã được tạo ra.
        session_id = generate_session_id() # tạo một session ID mới bằng cách sử dụng hàm generate_session_id đã được định nghĩa trong module security. Hàm này sẽ tạo ra một chuỗi ngẫu nhiên có độ dài 32 byte và trả về chuỗi đó dưới dạng session ID.

        new_session = Session(
            session_id = session_id,
            user_id = user_id
        )
        await new_session.insert() 
        return new_session # trả về đối tượng Session đã được tạo ra, bao gồm session_id
    async def get_user_id_from_session(self, session_id: str):
        # kiếm tra session có hợp lệ không và lấy user id
        session = await Session.find_one(Session.session_id == session_id) 
        if session:
        # Nếu expire_at chưa có múi giờ (naive), ép nó về UTC
            if session.expire_at.tzinfo is None:
                expire_at = session.expire_at.replace(tzinfo=timezone.utc)
            else:
                expire_at = session.expire_at
            
            if expire_at > datetime.now(timezone.utc):
                return session.user_id
        return None
    
    async def delete_session(self, session_id: str):
        
        session = await Session.find_one(Session.session_id == session_id) 
        if session: 
            await session.delete() # xóa session
session = REPOSession() 