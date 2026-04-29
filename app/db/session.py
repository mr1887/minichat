from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from app.core.config import settings
from app.db.base import all_models
import logging

# Thiết lập logging để dễ dàng theo dõi trạng thái kết nối
logger = logging.getLogger(__name__)

async def init_db():
    """
    Khởi tạo kết nối MongoDB và thiết lập Beanie ODM
    """
    try:
        
        mongodb_url = getattr(settings, "MONGODB_URL", "mongodb://localhost:27017/chat")
        
        # Tạo client kết nối
        client = AsyncIOMotorClient(mongodb_url)
        
        # Kiểm tra kết nối bằng cách gửi lệnh ping 
        await client.admin.command('ping')
        logger.info("Kết nối MongoDB thành công")

        # Khởi tạo Beanie với danh sách model từ base.py
        await init_beanie(
            database=client.get_default_database(),
            document_models=all_models
        )
        logger.info("Khởi tạo Beanie ODM hoàn tất với các models: %s", [m.__name__ for m in all_models])

    except Exception as e:
        logger.error("Lỗi khi khởi tạo Database: %s", e)
        
        raise e