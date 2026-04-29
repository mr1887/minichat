from datetime import datetime, timezone


from fastapi import Depends, HTTPException, Response, status, Request
from fastapi.security import OAuth2PasswordRequestForm

from app import repositories

from app.core.security import get_password_hash, verify_password
from app.models import User
from app.repositories.repo_user import user as user_repo
from app.repositories.repo_session import session 

from app.schemas.User import UserCreate, UserResponse
class UserService:
    # 1. Hàm này nên để ra ngoài hoặc dùng staticmethod
    @staticmethod
    def get_session_id_from_cookie(request: Request):
        return request.cookies.get("session_id")

    async def create(self, obj_in: UserCreate) -> User:
        # Băm mật khẩu ngay 
        hashed_pwd = get_password_hash(obj_in.password)
        
        db_obj = User(
            email=obj_in.email,
            hashed_password=hashed_pwd,
            username=obj_in.username,
            is_active=True,
            createdAt=datetime.now(timezone.utc),
            updatedAt=datetime.now(timezone.utc)
        )
        
        await user_repo.save_user(db_obj)
        db_obj.id = str(db_obj.id)
        return db_obj

    async def register(self, user_in: UserCreate):
        user = await user_repo.get_by_email(user_in.email)
        if user:
            raise HTTPException(status_code=400, detail="Email already registered")
        return await self.create(user_in)
    
    
    async def login(self, response: Response, form_data: OAuth2PasswordRequestForm):
        user = await user_repo.get_by_email(form_data.username)
        if not user or not verify_password(form_data.password, user.hashed_password):
            raise HTTPException(status_code=400, detail="Incorrect email or password")

        # Lưu session
        new_session = await session.create(user_id=str(user.id))
        
        response.set_cookie(
            key="session_id",
            value=new_session.session_id,
            httponly=True,   
            max_age=86400,
            samesite="lax"
        )
        return {"message": "Login successful"}
    
    async def logout(self, response: Response, session_id: str):
        if session_id:
            await session.delete_session(session_id)
        response.delete_cookie("session_id")
        return {"message": "Logged out"}

user_service = UserService()