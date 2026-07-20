Real-time Web Chat Mini API 🚀
Dự án này là hệ thống backend cho một ứng dụng trò chuyện trực tuyến (Web Chat) thời gian thực. Hệ thống được xây dựng trên nền tảng FastAPI, tận dụng WebSockets để xử lý giao tiếp real-time, kết hợp với kiến trúc phân lớp rõ ràng để đảm bảo hiệu suất, khả năng mở rộng và dễ dàng bảo trì.

🛠 Công nghệ sử dụng
Framework chính: FastAPI

Giao tiếp thời gian thực: WebSockets

Cơ sở dữ liệu: MongoDB (lưu trữ tin nhắn, người dùng, hội thoại) & Redis (quản lý session, rate limiting, pub/sub)

Xác thực: JWT (JSON Web Tokens)

Data Validation: Pydantic
📂 Cấu trúc thư mục (Project Structure)
Dự án áp dụng mô hình thiết kế Repository Pattern và Service Layer nhằm tách biệt Logic nghiệp vụ (Business Logic) khỏi Logic truy xuất dữ liệu (Data Access Logic).
├── app/
│   ├── api/                # Tầng Controller: Định nghĩa các API routes và WebSockets
│   │   ├── v1/endpoints/   # Các API endpoints phiên bản 1
│   │   │   ├── api.py            # Khai báo gộp các router
│   │   │   ├── auth.py           # API đăng nhập/đăng ký
│   │   │   ├── conversations.py  # API quản lý cuộc trò chuyện
│   │   │   ├── message.py        # API xử lý tin nhắn
│   │   │   └── websocket.py      # Điểm kết nối WebSocket cho real-time chat
│   │   └── deps.py         # Dependencies injection (ví dụ: get_db, get_current_user)
│   │
│   ├── core/               # Cấu hình lõi của ứng dụng
│   │   ├── config.py       # Cấu hình biến môi trường (Settings)
│   │   └── security.py     # Hash mật khẩu, tạo token JWT
│   │
│   ├── db/                 # Kết nối và khởi tạo Cơ sở dữ liệu
│   │   ├── database.py     # Khởi tạo kết nối DB chính
│   │   ├── redis.py        # Khởi tạo kết nối Redis
│   │   └── session.py      # Quản lý phiên làm việc DB
│   │
│   ├── middleware/         # Các Middleware can thiệp vào request/response
│   │   ├── auth_mw.py      # Middleware kiểm tra xác thực
│   │   ├── cors.py         # Cấu hình Cross-Origin Resource Sharing
│   │   ├── exception.py    # Xử lý lỗi (Exception handling) tập trung
│   │   ├── logging.py      # Ghi log các request
│   │   └── rate_limit.py   # Chống spam/DDoS api
│   │
│   ├── models/             # Schema của Database (ORM/ODM Models)
│   │   ├── Conversations.py
│   │   ├── Messages.py
│   │   ├── Presences.py    # Trạng thái online/offline của user
│   │   ├── Session.py
│   │   └── User.py
│   │
│   ├── repositories/       # Tầng Data Access: Trực tiếp thao tác với Database (CRUD)
│   │   ├── repo_conversation.py
│   │   ├── repo_message.py
│   │   ├── repo_session.py
│   │   └── repo_user.py
│   │
│   ├── schemas/            # Pydantic Models: Validate dữ liệu đầu vào/đầu ra của API
│   │   ├── Conversations.py
│   │   ├── Messages.py
│   │   ├── Presences.py
│   │   └── User.py
│   │
│   ├── services/           # Tầng Business Logic: Xử lý nghiệp vụ lõi
│   │   ├── connection_manager.py  # Trọng tim của WebSockets: Quản lý các kết nối đang active, broadcast tin nhắn
│   │   ├── conversation_service.py
│   │   ├── message_service.py
│   │   └── user_service.py
│   │
│   └── main.py             # Điểm entry-point khởi chạy ứng dụng FastAPI
│
└── .gitignore              # Bỏ qua các file không cần push lên Git
🏗 Luồng xử lý dữ liệu (Data Flow)
Khi một Client gửi Request hoặc một tin nhắn qua WebSocket, luồng dữ liệu sẽ đi qua các bước sau:

Client -> Middleware (Kiểm tra CORS, Rate Limit, Logging).

API/Router (app/api/v1/endpoints/): Tiếp nhận request, kiểm tra quyền bằng Dependencies (deps.py), validate dữ liệu bằng Schemas (Pydantic).

Services (app/services/): Nhận dữ liệu hợp lệ từ API, thực thi các logic nghiệp vụ phức tạp (ví dụ: gửi tin nhắn qua connection_manager.py tới các user khác).

Repositories (app/repositories/): Service gọi Repository để thực hiện lưu/đọc dữ liệu.

Models/DB (app/models/, app/db/): Repository tương tác với Database thực tế.

Trả kết quả ngược lại cho Client.

🚀 Hướng dẫn cài đặt và chạy dự án (Getting Started)
1. Yêu cầu hệ thống (Prerequisites)
Python 3.9+
Đã cài đặt và cấu hình Database (ví dụ: MongoDB) và Redis (tuỳ thuộc vào thiết lập trong thư mục db/).

2. Cài đặt môi trường
Clone dự án về máy:

Bash
git clone <địa-chỉ-repo-của-bạn>
cd <tên-thư-mục-dự-án>
Tạo và kích hoạt môi trường ảo (Virtual Environment):

Bash
python -m venv venv
# Trên Windows:
venv\Scripts\activate
# Trên Linux/macOS:
source venv/bin/activate
Cài đặt các thư viện cần thiết:

Bash
pip install -r requirements.txt
(Lưu ý: Hãy đảm bảo bạn đã tạo file requirements.txt bằng lệnh pip freeze > requirements.txt nếu chưa có).

3. Cấu hình biến môi trường
Tạo một file .env ở thư mục gốc (ngang hàng với main.py) và cấu hình các biến môi trường cần thiết (dựa vào thiết lập trong core/config.py).
Ví dụ:

Đoạn mã
PROJECT_NAME="Real-time Web Chat"
DATABASE_URL="mongodb://localhost:27017"
REDIS_URL="redis://localhost:6379"
SECRET_KEY="your-super-secret-key"
4. Khởi chạy ứng dụng
Chạy server FastAPI bằng uvicorn:

Bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
Bảng điều khiển Swagger UI (Tài liệu API tự động) sẽ có sẵn tại: http://localhost:8000/docs
