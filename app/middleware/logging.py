# ghi nhật kí yêu cầu và phản hồi, giúp theo dõi hoạt động của ứng dụng và phát hiện lỗi
from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request
class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # ghi lại thông tin về yêu cầu
        print(f"Request: {request.method} {request.url}")
        response = await call_next(request)
        # ghi lại thông tin về phản hồi
        print(f"Response status: {response.status_code}")
        return response
