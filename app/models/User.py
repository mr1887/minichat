from beanie import Document, PydanticObjectId # Beanie Document là một lớp cơ sở cho các mô hình dữ liệu, cung cấp các phương thức để tương tác với MongoDB
from pydantic import BaseModel, BeforeValidator, ConfigDict, Field # Pydantic BaseModel là một lớp cơ sở cho các mô hình dữ liệu, cung cấp các phương thức để xác thực và chuyển đổi dữ liệu
from typing import Annotated, List, Optional # Các kiểu dữ liệu để định nghĩa các trường trong mô hình
from datetime import datetime, timezone 

class User(Document):
    id : Optional[PydanticObjectId] = Field(None, alias="_id")
    username : str = Field(..., min_length = 3) 
    
    hashed_password : str = Field(..., min_length = 6) # mat khau da bam 
    
    email : str = Field(..., pattern = r'^\S+@\S+\.\S+$')
   
    displayName : Optional[str] = Field(None, max_length = 100) 
    
    avatarUrl : Optional[str] = Field(None) 
    
    createdAt : datetime = Field(default_factory=lambda: datetime.now(timezone.utc)) 
    
    updatedAt : datetime = Field(default_factory=lambda: datetime.now(timezone.utc)) 
    
    class Settings:
        name = 'users'
        
        model_config = ConfigDict(
        populate_by_name=True,      # Cho phép dùng cả 'id' và '_id'
        arbitrary_types_allowed=True # Cho phép ObjectId
        )
        
        def __str__(self):
            return f"User(id={self.id}, username={self.username}, email={self.email})"
        
