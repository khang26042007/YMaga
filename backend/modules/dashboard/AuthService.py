from core.dependencies import *
from core.exceptions import *
from core.security import *
from shared.response import *
from shared.validator import *
from shared.cookies import *
from services.file_handler import *
from fastapi import Response

class AuthService:
   
   def login_service(payload, res: Response):
      if not validate_admin_login_form(payload):
         raise InvalidContentError("Vui lòng nhập cả tên người dùng và mật khẩu")
      
      sql = """
      SELECT * FROM users
      WHERE username = %s
      AND (role = 'admin' OR role = 'mod')
      """
      username = payload["username"]
      input_pwd = payload["password"]

      data = db_query(sql, (username,))
      if not data:
         raise AuthError("Tên đăng nhập hoặc mật khẩu không đúng, vui lòng thử lại")
      
      hash_pwd = data[0]["password"]
      check_pwd = verify_password(input_pwd, hash_pwd)
      if check_pwd:
         issued = data[0]["last_changed_pwd"]
         token_payload = {
            "username": payload["username"],
            "role": data[0]["role"]
         }
         cookies = {
            "admin-access-token": create_jwt(token_payload, issued)
         }
         set_cookies(res, cookies)
         return success()
      else:
         raise AuthError("Tên đăng nhập hoặc mật khẩu không đúng, vui lòng thử lại")

   def logout_service(res: Response):
      clear_admin_cookies()
      return success()
    
   def verify_service(res: Response, token):
      try:
         verify = get_current_user(token)
      except:
         raise UserVerifyError("Lỗi xác thực")
      
      sql = """
      SELECT username, display_name, role, last_changed_pwd 
      FROM users
      WHERE username = %s
      AND (role = 'admin' OR role = 'mod')
      """

      data = db_query(sql, (verify["user"]["username"],))
      if not data:
         raise ForbiddenError("Không có quyền truy cập")
      
      last_changed_pwd = int(
         datetime.fromisoformat(
            str(data[0]["last_changed_pwd"])
         ).timestamp()
      )
      token_issued = verify["iat"]
      if last_changed_pwd > token_issued:
         raise UserVerifyError("Phiên đăng nhập không hợp lệ hoặc đã hết hạn")
      
      return success({
         "username": data[0]["username"],
         "display_name": data[0]["display_name"],
         "role": data[0]["role"]
      })
      