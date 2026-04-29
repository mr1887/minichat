from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse
from app import repositories

class AuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        path = request.url.path
        
        # Bỏ qua các đường dẫn không cần xác thực
        EXEMPT_PATHS = [
            "/api/v1/auth/login", 
            "/api/v1/auth/register", 
            "/api/v1/auth/logout",
            "/docs", 
            "/redoc", 
            "/openapi.json"
        ]
        
        if path in EXEMPT_PATHS:
            return await call_next(request)

        # Kiểm tra Session
        session_id = request.cookies.get("session_id")
        
        if not session_id:
            return JSONResponse(
                status_code=401, 
                content={"detail": "No session found"}
            )

        user_id = await repositories.session.get_user_id_from_session(session_id)
        if not user_id:
            return JSONResponse(
                status_code=401, 
                content={"detail": "Session expired"}
            )

        # Lưu user_id vào state để các endpoint khác có thể dùng
        request.state.user_id = user_id
        
        return await call_next(request)