from psycopg2.errors import UniqueViolation, ForeignKeyViolation
from datetime import datetime
from core.dependencies import *
from core.exceptions import *
from shared.response import *
from shared.validator import *
from shared.slug import *

class PostService:

   def get_posts_list(token):
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")
      
      if not validate_moderation(verify["user"]["role"]):
         raise ForbiddenError("Không có quyền truy cập")
      
      sql = """
      SELECT
         ar.article_id   AS id,
         ar.slug,
         ar.title,
         ar.subtitle,
         ar.cover_url    AS cover,
         COUNT(DISTINCT la.article_id) AS likes_count,
         COUNT(DISTINCT cmt.id) AS comments_count,
         ar.status,
         ar.created_at,
         ar.published_at,
         ar.updated_at
      FROM articles ar
      LEFT JOIN liked_article la
         ON la.article_id = ar.article_id
      LEFT JOIN article_comments cmt
         ON cmt.article_id = ar.article_id
      GROUP BY
         ar.article_id,
         ar.slug,
         ar.title,
         ar.subtitle,
         ar.cover_url,
         ar.status,
         ar.created_at,
         ar.published_at,
         ar.updated_at;
      """

      data = db_query(sql)
      return success({
         "count": len(data),
         "posts": data
      })

   def create_post(payload, token):
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")
      
      if not validate_moderation(verify["user"]["role"]):
         raise ForbiddenError("Không có quyền truy cập")
      
      if not validate_new_post(payload):
         raise InvalidContentError
      
      sql = """
      INSERT INTO articles
         (topic_id, slug, title, subtitle, body, tags, cover_url, status, published_at)
      VALUES
         (%s, %s, %s, %s, %s, %s, %s, %s, to_timestamp(%s))
      """

      topic_id = payload["topic_id"]
      slug = slugify(payload["title"])
      title = payload["title"]
      subtitle = payload["subtitle"]
      body = payload["body"]
      tags = payload["tags"] if "tags" in payload else None
      cover = payload["cover"]
      status = payload["status"]
      published_at = int(datetime.now().timestamp()) if status == "published" else None

      try:
         db_query(
            sql, 
            (topic_id, slug, title, subtitle, body, tags, cover, status, published_at), 
            fetch=False
         )
         return success()
      except UniqueViolation:
         raise InvalidContentError("Vui lòng đặt tiêu đề khác để tránh trùng slug")
      except ForeignKeyViolation:
         raise InvalidContentError("Topic không tồn tại")
      except Exception as e:
         raise InvalidContentError(str(e))

   def get_post_info(id, token):
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")
      
      if not validate_moderation(verify["user"]["role"]):
         raise ForbiddenError("Không có quyền truy cập")
      
      sql = """
      SELECT 
         ar.article_id   AS id,
         ar.slug,
         ar.title,
         ar.subtitle,
         ar.body,
         ar.cover_url    AS cover,
         ar.tags,
         ar.status,
         ar.created_at,
         ar.published_at,
         ar.updated_at,
         json_build_object(
            'topic_id', t.topic_id,
            'name', t.name,
            'cover', t.cover_url
         ) AS topic
      FROM articles ar
      JOIN topics t ON t.topic_id = ar.topic_id
      WHERE ar.article_id = %s;
      """
      data = db_query(sql, (id,))
      if not data:
         raise NotFoundError("Bài viết không tồn tại")
      return success(data[0])
   
   def edit_post(id, payload, token):
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")
      
      if not validate_moderation(verify["user"]["role"]):
         raise ForbiddenError("Không có quyền truy cập")
      
      sql = """
      UPDATE articles
      SET
         topic_id = COALESCE(%s, topic_id)
         slug = COALESCE(%s, slug),
         title = COALESCE(%s, title),
         subtitle = COALESCE(%s, subtitle),
         body = COALESCE(%s, body),
         cover_url = COALESCE(%s, cover_url),
         status = COALESCE(%s, status),
         tags = COALESCE(%s, tags)
      WHERE article_id = %s
      """

      topic_id = payload["topic_id"] if "topic_id" in payload else None
      slug = payload["slug"] if "slug" in payload else None
      title = payload["title"] if "title" in payload else None
      subtitle = payload["subtitle"] if "subtitle" in payload else None
      body = payload["body"] if "body" in payload else None
      cover_url = payload["cover_url"] if "cover_url" in payload else None
      status = payload["status"] if "status" in payload else None
      tags = payload["tags"] if "tags" in payload and isinstance(tags, list) else None
 
      try:
         db_query(
            sql, 
            (topic_id, slug, title, subtitle, body, cover_url, status, tags, id), 
            fetch=False
         )
         return success()
      except UniqueViolation:
         raise InvalidContentError("Slug đã được sử dụng, vui lòng dùng slug khác")
      except Exception:
         raise NotFoundError("Bài viết không tồn tại")
   
   def delete_post(id, token):
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")
      
      if not validate_moderation(verify["user"]["role"]):
         raise ForbiddenError("Không có quyền truy cập")
      
      sql = """
      DELETE FROM articles
      WHERE article_id = %s
      """

      db_query(sql, (id,), fetch=False)
      return success()
