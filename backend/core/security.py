from dotenv import load_dotenv
import jwt
import bcrypt
import os
import datetime

load_dotenv()

def create_jwt(user: str, expire_min: int):
    """
    Tạo JWT từ object user.
    Object user bao gồm: 
        `username`: tên người dùng
        `display_name`: tên hiển thị
    """
    return jwt.encode(
        {
            "user": user,
            "exp": datetime.datetime.now()
                + datetime.timedelta(minutes=expire_min)
        },
        os.getenv("JWT_SECRET"),
        algorithm="HS256"
    )

def verify_jwt(token: str):
    """
    Xác thực JWT.
    Trả về payload là thông tin user bao gồm: 
        `username`: tên người dùng
        `display_name`: tên hiển thị
    """
    try:
        return jwt.decode(
            token,
            os.getenv("JWT_SECRET"),
            algorithms=["HS256"]
        )
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None
    
def hash_password(password: str):
    """
    Mã hoá password theo chuẩn bcrypt.
    """
    return bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    ).decode()

def verify_password(password: str, hashed: str):
    """
    Kiểm tra mật khẩu đúng bằng cách 
    so sánh chuỗi mã hoá bcrypt 
    xem có khớp với password nhập vào không.
    """
    return bcrypt.checkpw(
        password.encode(),
        hashed.encode()
    )