from fastapi.responses import JSONResponse
from shared.response import pending, error
from shared.cookies import clear_cookies

class InvalidContentError(Exception):
    def __init__(self,msg="Thiếu tham số"):
        self.msg = msg

class PendingModerationError(Exception):
    def __init__(self,msg):
        self.msg = msg

class AuthError(Exception):
    def __init__(self,msg):
        self.msg = msg

class UserVerifyError(Exception):
    def __init__(self,msg):
        self.msg = msg

class ForbiddenError(Exception):
    def __init__(self,msg):
        self.msg = msg

class ConflictError(Exception):
    def __init__(self,msg):
        self.msg = msg

class NotFoundError(Exception):
    def __init__(self,msg):
        self.msg = msg

class FileNotSupportError(Exception):
    def __init__(self,msg):
        self.msg = msg

def pending_handler(request, exc: PendingModerationError):
    return JSONResponse(
        status_code=202,
        content=pending(exc.msg)
    )

def invalid_content_handler(request, exc: InvalidContentError):
    return JSONResponse(
        status_code=400,
        content=error(exc.msg)
    )

def user_verify_handler(request, exc: UserVerifyError):
    res = JSONResponse(
        status_code=401,
        content=error(exc.msg)
    )
    clear_cookies(res)
    return res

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

def conflict_handler(request, exc: ConflictError):
    return JSONResponse(
        status_code=409,
        content=error(exc.msg)
    )

def file_error_handler(request, exc: ConflictError):
    return JSONResponse(
        status_code=409,
        content=error(exc.msg)
    )