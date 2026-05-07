from psycopg2.errors import UniqueViolation, ForeignKeyViolation
from datetime import datetime, timezone
from core.dependencies import *
from core.exceptions import *
from shared.response import *
from shared.validator import *
from shared.text_process import *
from services.search_handler import *

class PostService:

   def get_posts_list(limit, offset, token):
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
         ar.updated_at
      LIMIT %s
      OFFSET %s
      """

      data = db_query(sql, (limit, (offset - 1) * limit))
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
         (%s, %s, %s, %s, %s, %s, %s, %s, %s::timestamptz)
      RETURNING article_id AS id
      """

      topic_id = payload["topic_id"]
      payload["slug"] = slugify(payload["title"])
      slug = payload["slug"]
      title = payload["title"]
      subtitle = payload["subtitle"]
      body = payload["body"]
      tags = payload["tags"] if "tags" in payload else None
      cover = payload["cover"]
      status = payload["status"]
      payload["published_at"] = datetime.now(timezone.utc).isoformat() if status == "published" else None
      published_at = payload["published_at"]

      try:
         data = db_query(
            sql, 
            (topic_id, slug, title, subtitle, body, tags, cover, status, published_at)
         )
      except UniqueViolation:
         raise InvalidContentError("Vui lòng đặt tiêu đề khác để tránh trùng slug")
      except ForeignKeyViolation:
         raise InvalidContentError("Topic không tồn tại")
      except Exception as e:
         raise InvalidContentError(str(e))
      
      id = data[0]["id"]
      index_new_post(id, payload)

      return success()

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
   
   def edit_post(id, payload: dict, token):
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")
      
      if not validate_moderation(verify["user"]["role"]):
         raise ForbiddenError("Không có quyền truy cập")
      
      sql = """
      UPDATE articles
      SET
         topic_id = COALESCE(%s, topic_id),
         slug = COALESCE(%s, slug),
         title = COALESCE(%s, title),
         subtitle = COALESCE(%s, subtitle),
         body = COALESCE(%s, body),
         cover_url = COALESCE(%s, cover_url),
         status = COALESCE(%s, status),
         tags = COALESCE(%s, tags),
         published_at = COALESCE(%s, published_at),
         updated_at = now()
      WHERE article_id = %s
      """

      topic_id = payload.get("topic_id") if payload.get("topic_id") else None
      slug = payload.get("slug", slugify(payload.get("title")))
      title = payload.get("title")
      subtitle = payload.get("subtitle")
      body = payload.get("body")
      cover_url = payload.get("cover") if payload.get("cover") else None
      status = payload.get("status")
      payload["published_at"] = datetime.now(timezone.utc).isoformat() if status == "published" else None
      published_at = payload.get("published_at")

      tags = payload.get("tags")
      tags = tags if isinstance(tags, list) else None
 
      try:
         db_query(
            sql, 
            (topic_id, slug, title, subtitle, body, cover_url, status, tags, published_at, id), 
            fetch=False
         )
      except UniqueViolation:
         raise InvalidContentError("Slug đã được sử dụng, vui lòng dùng slug khác")
      except Exception:
         raise NotFoundError("Bài viết không tồn tại")
      
      update_post(id, payload)
      
      return success()
   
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
      try:
         delete_post(id)
      except:
         pass

      return success()
