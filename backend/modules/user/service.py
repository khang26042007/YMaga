from core.dependencies import *
from core.exceptions import *
from core.security import *
from shared.response import *
from shared.validator import *
from shared.cookies import *
from fastapi import Response
from datetime import datetime

class UserService:
   
   def login_service(payload, res: Response):
      if not validate_login_form(payload):
         raise InvalidContentError("Vui lòng nhập cả tên người dùng và mật khẩu")
      
      sql = """
      SELECT * FROM users
      WHERE username = %s
      """
      username = payload["username"]
      input_pwd = payload["password"]
      remember = payload["remember"]

      data = db_query(sql, (username,))
      if not data:
         raise AuthError("Tên đăng nhập hoặc mật khẩu không đúng, vui lòng thử lại")
      
      hash_pwd = data[0]["password"]
      check_pwd = verify_password(input_pwd, hash_pwd)
      if check_pwd:
         issued = data[0]["last_changed_pwd"]
         cookies = {
            "access-token": create_jwt(payload["username"], issued),
            "remember": remember
         }
         if remember == "true":
            expired_time = 10*365*24*60*60
         else:
            expired_time = None
         set_cookies(res, cookies, expired_time)
         return success()
      else:
         raise AuthError("Tên đăng nhập hoặc mật khẩu không đúng, vui lòng thử lại")
      
   def register_service(payload):
      if not validate_reg_form(payload):
         raise InvalidContentError("Vui lòng nhập đầy đủ thông tin")
      
      display_name = payload["display_name"] if "display_name" in payload else None
      username = payload["username"]
      password = payload["password"]
      # confirm_pwd = payload["confirm_password"]

      if not validate_username(username):
         raise InvalidContentError("Tên người dùng phải viết liền không dấu, viết thường và không kèm ký tự đặc biệt")
      if not validate_password(password):
         raise InvalidContentError("Yêu cầu độ dài mật khẩu tối thiểu 8 ký tự")
      # if confirm_pwd != password:
      #    raise InvalidContentError("Xác nhận mật khẩu không khớp")
      
      sql = """
      INSERT INTO users
      (username, password, display_name, role)
      VALUES (%s, %s, %s, 'user')
      ON CONFLICT (username) DO NOTHING
      """

      try:
         hashed_pwd = hash_password(password)
         db_query(sql, (username, hashed_pwd, display_name), fetch=False)
         return success()
      except:
         raise ConflictError("Tài khoản đã tồn tại")
      
   def verify_service(res: Response, token):
      try:
         verify = get_current_user(token)
      except:
         return success()
      
      sql = """
      SELECT username, display_name, role, last_changed_pwd 
      FROM users
      WHERE username = %s
      """

      data = db_query(sql, (verify["user"],))
      if not data:
         raise UserVerifyError("Lỗi xác thực")
      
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
   
   def logout(res: Response):
      clear_cookies(res)
      return success()
   
   def password_change_service(res: Response, payload, old_cookies):
      try:
         token = old_cookies.get("access-token")
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")
      
      if not validate_pwd_change_form(payload):
         raise InvalidContentError("Vui lòng nhập đầy đủ thông tin")

      old_pwd = payload["old_password"]
      new_pwd = payload["new_password"]
      confirm_pwd = payload["confirm_new_password"]

      if not validate_password(new_pwd):
         raise InvalidContentError("Yêu cầu độ dài mật khẩu tối thiểu 8 ký tự")
      if new_pwd == old_pwd:
         raise AuthError("Mật khẩu cũ không được giống mật khẩu mới")
      if new_pwd != confirm_pwd:
         raise AuthError("Xác nhận mật khẩu không khớp")

      data = db_query(
         """
         SELECT password
         FROM users
         WHERE username = %s
         """, 
         (verify["user"],)
      )
      if not data:
         raise AuthError("Lỗi xác thực")

      hashed_pwd = data[0]["password"]
      if not verify_password(old_pwd, hashed_pwd):
         raise AuthError("Mật khẩu cũ không đúng")
      
      new_hashed_pwd = hash_password(new_pwd)
      data = db_query(
         """
         UPDATE users
         SET 
            password = u.password,
            last_changed_pwd = now()
         FROM (VALUES (%s)) AS u(password)
         WHERE username = %s
         RETURNING last_changed_pwd
         """, 
         (new_hashed_pwd, verify["user"],)
      )

      remember = old_cookies.get("remember")
      issued = data[0]["last_changed_pwd"]
      cookies = {
         "access-token": create_jwt(verify["user"], issued),
         "remember": remember
      }
      if remember == "true":
         expired_time = 10*365*24*60*60
      else:
         expired_time = None
      set_cookies(res, cookies, expired_time)
      
      return success()
   
   def user_edit(res: Response, payload, cookies):
      try:
         token = cookies.get("access-token")
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")

      new_display_name = payload["display_name"] if "display_name" in payload else None
      new_username = payload["username"] if "username" in payload else None

      try:
         db_query(
            """
            UPDATE users
            SET 
               username = COALESCE(%s, username),
               display_name = COALESCE(%s, display_name)
            WHERE username = %s
            """, 
            (new_username, new_display_name, verify["user"],),
            fetch=False
         )
      except:
         raise ConflictError("Tên người dùng đã tồn tại")
      
      remember = cookies.get("remember")
      old_payload = verify_jwt(token)
      issued = datetime.fromtimestamp(old_payload["iat"])
      cookies = {
         "access-token": create_jwt(new_username, issued),
         "remember": remember
      }
      if remember == "true":
         expired_time = 10*365*24*60*60
      else:
         expired_time = None
      set_cookies(res, cookies, expired_time)
      
      return success()
   
   def liked_posts(limit, offset, token):
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")

      data = db_query(
         """
         SELECT 
            ar.article_id AS id, 
            ar.slug,
            ar.title,
            ar.cover_url AS cover,
            ar.published_at,
            li.liked_at,
            json_build_object(
               'topic_id', t.topic_id,
               'slug', t.slug,
               'name', t.name,
               'description', t.description,
               'cover', t.cover_url
            ) AS topic
         FROM liked_article li
         JOIN articles ar ON ar.article_id = li.article_id
         JOIN topics t ON t.topic_id = ar.topic_id
         WHERE li.username = %s
         LIMIT %s OFFSET %s
         """, 
         (verify["user"], limit, (offset - 1) * limit)
      )
      
      return success({
         "count": len(data),
         "posts": data
      })
   
   def liked_topics(limit, offset, token):
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")

      data = db_query(
         """
         SELECT 
            ar.topic_id AS id, 
            ar.slug,
            ar.name,
            ar.description,
            ar.cover_url AS cover,
            li.liked_at,
            (
               SELECT COUNT(*)
               FROM articles ar
               WHERE ar.topic_id = li.topic_id
            ) AS posts_count
         FROM liked_topic li
         JOIN topics ar ON ar.topic_id = li.topic_id
         WHERE li.username = %s
         LIMIT %s OFFSET %s
         """, 
         (verify["user"], limit, (offset - 1) * limit)
      )
      
      return success({
         "count": len(data),
         "topics": data
      })