from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from app.models.User import User
from app.models.Conversations import Conversations
from app.models.Messages import Messages

async def init_db():
    # Khởi tạo client
    client = AsyncIOMotorClient("mongodb://localhost:27017")
    
    
    db = client.get_database("wechat_db") 
    
    await init_beanie(
        database=db,
        document_models=[User, Conversations, Messages]
    )
    print("MongoDB & Beanie initialized!")