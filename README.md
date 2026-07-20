# Real-time Web Chat Mini API

Một hệ thống Backend mạnh mẽ và mở rộng dành cho ứng dụng trò chuyện trực tuyến (Web Chat) thời gian thực. Dự án được xây dựng với kiến trúc phân lớp (Layered Architecture), tối ưu hóa luồng dữ liệu cho các ứng dụng yêu cầu độ trễ thấp bằng cách tận dụng sức mạnh của WebSockets và cơ sở dữ liệu NoSQL.

##  Tính năng nổi bật (Key Features)

- **Giao tiếp thời gian thực (Real-time):** Quản lý kết nối và truyền tải tin nhắn tức thời thông qua WebSockets.
- **Kiến trúc rõ ràng (Clean Architecture):** Phân tách logic triệt để giữa Routers, Services, Repositories và Models, giúp dễ dàng bảo trì và mở rộng hệ thống.
- **Lưu trữ tối ưu:** Sử dụng MongoDB - giải pháp cơ sở dữ liệu hoàn hảo cho các ứng dụng real-time nhờ khả năng ghi/đọc tài liệu linh hoạt.
- **Xác thực bảo mật (Authentication):** Đăng ký/Đăng nhập an toàn với JWT (JSON Web Tokens) và middleware bảo vệ các endpoints.
- **Quản lý phiên & Caching:** Tích hợp Redis để xử lý rate limiting và tối ưu hóa trạng thái người dùng (Presences).

##  Công nghệ sử dụng (Tech Stack)

- **Ngôn ngữ:** Python 3.9+
- **Framework:** FastAPI
- **WebSockets:** Tích hợp sẵn trong FastAPI (starlette)
- **Cơ sở dữ liệu chính:** MongoDB (Motor / Beanie)
- **In-memory Database:** Redis
- **Xác thực:** PyJWT, Passlib
- **Data Validation:** Pydantic

##  Cấu trúc dự án (Project Structure)

Hệ thống được tổ chức theo **Repository Pattern** kết hợp **Service Layer**:

```text
├── app/
│   ├── api/                # Tầng Controller: Định nghĩa REST API & WebSockets
│   │   ├── v1/endpoints/   
│   │   │   ├── api.py            
│   │   │   ├── auth.py           
│   │   │   ├── conversations.py  
│   │   │   ├── message.py        
│   │   │   └── websocket.py      
│   │   └── deps.py         # Dependencies injection (get_db, current_user)
│   │
│   ├── core/               # Tầng Cấu hình & Bảo mật
│   │   ├── config.py       # Load biến môi trường
│   │   └── security.py     # Hash password, JWT generator
│   │
│   ├── db/                 # Khởi tạo kết nối Databases
│   │   ├── base.py
│   │   ├── database.py     # Kết nối MongoDB
│   │   ├── redis.py        # Kết nối Redis
│   │   └── session.py      
│   │
│   ├── middleware/         # Tầng Middleware can thiệp Request/Response
│   │   ├── auth_mw.py      
│   │   ├── cors.py         
│   │   ├── exception.py    # Global Error Handler
│   │   ├── logging.py      
│   │   └── rate_limit.py   
│   │
│   ├── models/             # Định nghĩa Database Schema (ODM/ORM)
│   │   ├── Conversations.py
│   │   ├── Messages.py
│   │   ├── Presences.py    
│   │   ├── Session.py
│   │   └── User.py
│   │
│   ├── repositories/       # Tầng truy xuất dữ liệu (Data Access Logic - CRUD)
│   │   ├── repo_conversation.py
│   │   ├── repo_message.py
│   │   ├── repo_session.py
│   │   └── repo_user.py
│   │
│   ├── schemas/            # Tầng Data Validation (Pydantic Models)
│   │   ├── Conversations.py
│   │   ├── Messages.py
│   │   ├── Presences.py
│   │   └── User.py
│   │
│   ├── services/           # Tầng nghiệp vụ lõi (Business Logic)
│   │   ├── connection_manager.py  # Quản lý WebSockets & Broadcast
│   │   ├── conversation_service.py
│   │   ├── message_service.py
│   │   └── user_service.py
│   │
│   └── main.py             # Entry-point khởi chạy server
│
└── .gitignore
```
## 🚀 Hướng dẫn Cài đặt & Chạy dự án (Getting Started)

### 1. Yêu cầu hệ thống (Prerequisites)

| Thành phần | Phiên bản / Yêu cầu |
| :--- | :--- |
| **Python** | 3.9+ |
| **MongoDB** | Bản Community hoặc MongoDB Atlas |
| **Redis** | Đang chạy ở cổng mặc định (`6379`) |

---

### 2. Thiết lập môi trường (Setup)
Tải mã nguồn về máy và di chuyển vào thư mục dự án:
git clone <URL-repository-của-bạn>
cd <Tên-thư-mục-dự-án>
2. Thiết lập môi trường (Setup)
Clone repository về máy của bạn:

Bash
git clone <URL-repository-của-bạn>
cd <Tên-thư-mục-dự-án>
Tạo và kích hoạt môi trường ảo (Virtual Environment):

Bash
# Tạo môi trường ảo
python -m venv venv

# Kích hoạt trên Windows:
venv\Scripts\activate

# Kích hoạt trên Linux / macOS:
source venv/bin/activate
Cài đặt các thư viện phụ thuộc:

Bash
pip install -r requirements.txt
3. Cấu hình Biến môi trường (Environment Variables)
Tạo một file .env ở thư mục gốc của dự án (ngang hàng với thư mục app) và điền các thông tin sau:

Đoạn mã
PROJECT_NAME="Real-time Web Chat"
VERSION="1.0.0"

# Database Configurations
MONGODB_URL="mongodb://localhost:27017"
MONGODB_DB_NAME="chat_db"

# Redis Configurations
REDIS_URL="redis://localhost:6379"

# Security Configurations
SECRET_KEY="thay-the-bang-mot-chuoi-bi-mat-cua-ban"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=1440
4. Khởi chạy Ứng dụng (Run the Application)
Khởi động server FastAPI thông qua Uvicorn:

Bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
Server sẽ chạy tại: http://localhost:8000

Tài liệu API (Swagger UI): http://localhost:8000/docs

Tài liệu API (ReDoc): http://localhost:8000/redoc

Tác giả 
Mr. 1887


