from pydantic import BaseModel, ConfigDict, EmailStr, Field
from datetime import datetime
from typing import Optional
class UserBase(BaseModel):
    username: str = Field(..., min_length=3)
    email: EmailStr
    displayName: Optional[str] = Field(None, max_length=100)
    avatarUrl: Optional[str] = None
# usercreate dùng để đăng ký tài khoản mới 

class UserCreate(UserBase):
    password : str = Field(..., max_length = 72)

# userlogin để đăng nhập tài khoản 
class UserLogin(BaseModel):
    username: str
    password: str = Field(..., max_length=72)
    
# userupdate để cập nhật thông tin tài khoản
class UserUpdate(BaseModel):
    displayName: Optional[str] = Field(None, max_length=100)
    avatarUrl: Optional[str] = None
# userrespone để trả về thông tin tài khoản sau khi đăng ký hoặc cập nhật
class UserResponse(UserBase):
    
    id: str = Field(alias="_id") 
    createdAt: datetime
    updatedAt: datetime

    
    model_config = ConfigDict(
        from_attributes=True,      
        populate_by_name=True,     # Cho phép đọc cả 'id' và '_id'
        arbitrary_types_allowed=True # Cho phép các kiểu dữ liệu như ObjectId
    )