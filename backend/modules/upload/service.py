from core.dependencies import *
from core.exceptions import *
from shared.response import *
from services.file_handler import *

class FileService:
   
   def upload(binary, content_type, token):
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")

      username = verify["user"]
      return success(upload_file(binary, content_type, username=username))
      