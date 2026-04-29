from fastapi import FastAPI
from contextlib import asynccontextmanager
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from app.api.v1.endpoints.api import api_router
from app.middleware.cors import setup_cors
from app.middleware.auth_mw import AuthMiddleware
from app.models.User import User 
from app.models.Session import Session
from app.models.Conversations import Conversations
from app.models.Messages import Messages

# Quản lý vòng đời ứng dụng (Lifespan)
@asynccontextmanager
async def lifespan(app: FastAPI):
   
    print("Connecting to MongoDB...")
    
    client = AsyncIOMotorClient("mongodb://localhost:27017")
    
    # Khởi tạo Beanie với database và các model
    await init_beanie(
        database=client.wechat_db, 
        document_models=[User, Session, Conversations, Messages]  # Đảm bảo bạn đã import Conversations và Messages
    )
    print("Beanie initialized successfully.")
    
    yield
    
    # đóng kết nối
    client.close()
    print("Server is shutting down...")

#  Khởi tạo FastAPI
app = FastAPI(
    title="WeChat Realtime Mini",
    description="Backend for realtime chat application using FastAPI, MongoDB",
    version="1.0.0",
    lifespan=lifespan
)

# Thiết lập CORS
setup_cors(app)

# Thêm Middleware
app.add_middleware(AuthMiddleware)

#  Kết nối các Router
app.include_router(api_router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"message": "Welcome to WeChat Realtime Mini API"}