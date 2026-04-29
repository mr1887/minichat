from pydantic import BaseModel,Field
from datetime import datetime
class PresenceBase(BaseModel):
    isOnline: bool = False
    lastActive : datetime = Field(default_factory=datetime.utcnow)
class PresenceResponse(PresenceBase):
    userId: str
    class Config:
        from_attributes = True
