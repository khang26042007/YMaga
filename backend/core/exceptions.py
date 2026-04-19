from fastapi.responses import JSONResponse
from shared.response import pending, error

class InvalidCommentError(Exception):
    pass

class PendingModerationError(Exception):
    def __init__(self,msg):
        self.msg = msg

class AuthError(Exception):
    def __init__(self,msg):
        self.msg = msg

class ForbiddenError(Exception):
    def __init__(self,msg):
        self.msg = msg

class NotFoundError(Exception):
    def __init__(self,msg):
        self.msg = msg

def pending_handler(request, exc: PendingModerationError):
    return JSONResponse(
        status_code=202,
        content=pending(exc.msg)
    )

def invalid_cmt_handler(request, exc: InvalidCommentError):
    return JSONResponse(
        status_code=400,
        content=error("Bình luận không hợp lệ")
    )

def unauthorized_handler(request, exc: AuthError):
    return JSONResponse(
        status_code=401,
        content=error(exc.msg)
    )

def forbidden_handler(request, exc: ForbiddenError):
    return JSONResponse(
        status_code=403,
        content=error(exc.msg)
    )

def not_found_handler(request, exc: NotFoundError):
    return JSONResponse(
        status_code=404,
        content=error(exc.msg)
    )
