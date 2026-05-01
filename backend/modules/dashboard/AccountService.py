from core.dependencies import *
from core.exceptions import *
from core.security import *
from shared.response import *
from shared.validator import *
from shared.text_process import *

class AccountService:

   def moderator_list(limit, offset, token):
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")
      
      if not validate_admin(verify["user"]["role"]):
         raise ForbiddenError("Không có quyền truy cập")

      sql = """
      SELECT 
         username,
         display_name,
         role
      FROM users
      WHERE role IN ('admin', 'mod')
      ORDER BY 
         display_name DESC NULLS LAST, 
         username DESC
      LIMIT %s OFFSET %s
      """
 
      data = db_query(sql, (limit, (offset - 1) * limit))
      return success(data)

   def create_moderator(payload, token):
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")
      
      if not validate_admin(verify["user"]["role"]):
         raise ForbiddenError("Không có quyền truy cập")
      if not validate_admin_reg_form(payload):
         raise InvalidContentError
      
      display_name = payload["display_name"] if "display_name" in payload else None
      username = payload["username"]
      password = payload["password"]
      role = payload["role"]

      if not validate_username(username):
         raise InvalidContentError("Tên người dùng phải viết liền không dấu, viết thường và không kèm ký tự đặc biệt")
      if not validate_password(password):
         raise InvalidContentError("Yêu cầu độ dài mật khẩu tối thiểu 8 ký tự")
      
      sql = """
      INSERT INTO users
      (username, password, display_name, role)
      VALUES (%s, %s, %s, %s)
      ON CONFLICT (username) DO NOTHING
      """

      try:
         hashed_pwd = hash_password(password)
         db_query(sql, (username, hashed_pwd, display_name, role), fetch=False)
         return success()
      except:
         raise ConflictError("Tài khoản đã tồn tại")
      
   def edit_moderator_role(payload, token):
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")
      
      if not validate_admin(verify["user"]["role"]):
         raise ForbiddenError("Không có quyền truy cập")
      if not validate_admin_edit_role(payload):
         raise InvalidContentError
      
      username = payload["username"]
      role = payload["role"]
      
      sql = """
      UPDATE users
      SET 
         username = u.username,
         role = u.role
      FROM (VALUES (%s, %s)) AS u(username, role)
      WHERE username = %s AND role IN ('admin', 'mod')
      """

      try:
         db_query(sql, (username, role), fetch=False)
         return success()
      except:
         raise ConflictError("Tên người dùng không tồn tại hoặc không phải quản trị viên")