from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI

def setup_cors(app: FastAPI):
    # Danh sách các nguồn (domain) được phép truy cập API 
    origins = [
        "http://localhost:3000",    # Domain của React/Next.js thường dùng
        "http://127.0.0.1:3000",
        "http://localhost:5173",
        "https://web.postman.co"   # Domain của Vite
        
    ]

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # Cho phép tất cả các nguồn
        #Phải là True để trình duyệt cho phép gửi Cookie (Session ID)
        allow_credentials=True, 
        # Cho phép tất cả các phương thức (GET, POST, PUT, DELETE,...)
        allow_methods=["*"],
        # Cho phép tất cả các headers
        allow_headers=["*"],
    )