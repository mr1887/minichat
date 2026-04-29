# gom tat ca middleware vao day
from .auth_mw import AuthMiddleware
from .cors import setup_cors
from .exception import ExceptionMiddleware
from .rate_limit import RateLimitMiddleware
def setup_middlewares(app):
    setup_cors(app)
    app.add_middleware(AuthMiddleware)
    app.add_middleware(ExceptionMiddleware)
    app.add_middleware(RateLimitMiddleware)
