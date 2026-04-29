from fastapi import APIRouter, Depends, HTTPException, Response, status, Request
from fastapi.security import OAuth2PasswordRequestForm
from app import repositories
from app.schemas.User import UserCreate, UserResponse
from app.core.security import verify_password
from app.services import user_service
from app.services.user_service import UserService

router = APIRouter()


@router.post("/register", response_model=UserResponse)
async def register(user_in: UserCreate):
    return await user_service.UserService().register(user_in)

@router.post("/login")
async def login(response: Response, form_data: OAuth2PasswordRequestForm = Depends()):
    return await user_service.UserService().login(response, form_data)

@router.post("/logout")
async def logout(response: Response, session_id: str = Depends(UserService.get_session_id_from_cookie)):
    return await UserService().logout(response, session_id)