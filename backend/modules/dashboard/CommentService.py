from core.dependencies import *
from core.exceptions import *
from shared.response import *
from shared.validator import *
from shared.text_process import *

class CommentService:

   def moderate_comment(id, payload, token):
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")
      
      if not validate_moderation(verify["user"]["role"]):
         raise ForbiddenError("Không có quyền truy cập")

      status = payload["status"]
 
      try:
         db_query(
            """
            UPDATE article_comments
            SET status = %s
            WHERE id = %s
            """, 
            (status, id), 
            fetch=False
         )
      except:
         raise NotFoundError("Bình luận không tồn tại")
      
      try:
         db_query(
            """
            UPDATE articles_moderation
            SET moderator_override = %s
            WHERE cmt_id = %s
            """, 
            (status, id), 
            fetch=False
         )
      except:
         pass

      return success()

   def get_flagged_comments(limit, offset, token):
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")
      
      if not validate_moderation(verify["user"]["role"]):
         raise ForbiddenError("Không có quyền truy cập")
      
      sql = """
      SELECT 
         cmt.id,
         cmt.username,
         cmt.rating,
         cmt.content,
         cmt.status,
         cmt.updated_at,
         ar.article_id,
         ar.title AS article_title
      FROM article_comments cmt
      JOIN articles ar ON cmt.article_id = ar.article_id
      WHERE cmt.status = 'review'
      ORDER BY cmt.updated_at DESC
      LIMIT %s OFFSET %s
      """
      data = db_query(sql, (limit, (offset - 1) * limit))
      return success({
         "count": len(data),
         "comments": data
      })