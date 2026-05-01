from core.dependencies import *
from core.exceptions import *
from shared.response import *
from shared.validator import *
from shared.text_process import *
from services.search_handler import admin_search_posts, search_topics

class SearchService:

   def topic_search(query, token):
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")
      
      if not validate_moderation(verify["user"]["role"]):
         raise ForbiddenError("Không có quyền truy cập")

      result = search_topics(query)

      return success({
         "count": len(result),
         "result": result
      })

   def post_search(query, token):
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")
      
      if not validate_moderation(verify["user"]["role"]):
         raise ForbiddenError("Không có quyền truy cập")
      
      result = admin_search_posts(query)

      return success({
         "count": len(result),
         "result": result
      })