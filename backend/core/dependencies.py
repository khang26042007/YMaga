from core.database import db_pool
from core.security import verify_jwt
from core.exceptions import AuthError
from fastapi import Cookie
from dotenv import load_dotenv

load_dotenv()

def db_query(sql: str, params=None, fetch=True):
    conn = db_pool.getconn()
    try:
        cur = conn.cursor()
        cur.execute(
            sql,
            params
        )
        if fetch:
            res = cur.fetchall()
            conn.commit()
            return res
        else:
            if cur.rowcount == 0:
                raise Exception
            conn.commit()
            return
    finally:
        db_pool.putconn(conn)

def get_current_user(token=Cookie(None)):
    user = verify_jwt(token)
    if not user:
        raise AuthError("Lỗi xác thực")
    return user

def optional_user(token=Cookie(None)):
    user = verify_jwt(token)
    if not user:
        return None
    return user