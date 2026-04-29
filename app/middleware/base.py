# cơ sở cho các middleware
# ví dụ: xác thực, logging, xử lý lỗi, v.v.
# tất cả các middleware sẽ kế thừa từ BaseHTTPMiddleware
from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request, HTTPException
class BaseMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # có thể thêm logic ở đây nếu cần
        response = await call_next(request)
        return response
