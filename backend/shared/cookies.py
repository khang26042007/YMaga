from fastapi import Response

def set_cookies(res: Response, payload: dict, exp: int = None):
    for (key, value) in payload.items():
        res.set_cookie(
            key=key,
            value=value,
            path="/",
            httponly=True,   # JS không đọc được
            secure=False,     # Chỉ gửi qua HTTPS
            samesite="Lax",  # CSRF protection
            max_age=exp
        )

def clear_cookies(res: Response):
    for key in ["access-token", "remember"]:
        res.delete_cookie(
            key=key,
            path="/",
            domain=None
        )

def clear_admin_cookies(res: Response):
    res.delete_cookie(
        key="admin-access-token",
        path="/",
        domain=None
    )