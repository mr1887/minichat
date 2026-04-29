from typing import Optional
from app.models.User import User
from app.schemas.User import UserCreate
from app.core.security import get_password_hash
from datetime import datetime, timezone

class REPOUser:
    async def get_by_email(self, email: str) -> Optional[User]:
        return await User.find_one(User.email == email)

    async def save_user(self, obj_in: User):
         return await obj_in.insert()       
        
    async def get_by_id(self, user_id: str) -> Optional[User]:
        return await User.get(user_id)
user = REPOUser()