from psycopg2.errors import UniqueViolation
from core.dependencies import *
from core.exceptions import *
from shared.response import *
from shared.validator import *
from shared.text_process import *
from services.search_handler import *

class TopicService:

   def get_topic_list(limit, offset, token):
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")
      
      if not validate_moderation(verify["user"]["role"]):
         raise ForbiddenError("Không có quyền truy cập")
      
      sql = """
      SELECT 
         t.topic_id AS id,
         t.name,
         t.description,
         t.cover_url AS cover,

         (
            SELECT COUNT(*)
            FROM articles ar
            WHERE ar.topic_id = t.topic_id
         ) AS posts_count,

         (
            SELECT json_agg(
               json_build_object(
                  'id', li.link_id,
                  'title', li.title,
                  'url', li.url
               )
            )
            FROM topic_links li
            WHERE li.topic_id = t.topic_id
         ) AS links

      FROM topics t
      LIMIT %s
      OFFSET %s
      """

      data = db_query(sql, (limit, (offset - 1) * limit))
      return success(data)

   def create_topic(payload, token):
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")
      
      if not validate_moderation(verify["user"]["role"]):
         raise ForbiddenError("Không có quyền truy cập")
      
      if not validate_new_topic(payload):
         raise InvalidContentError
      
      sql = """
      INSERT INTO topics
         (slug, name, description, cover_url)
      VALUES
         (%s, %s, %s, %s)
      RETURNING topic_id AS id
      """

      payload["slug"] = slugify(payload["name"])
      slug = payload["slug"]
      name = payload["name"]
      description = payload["description"]
      cover = payload["cover"]

      data = db_query(sql, (slug, name, description, cover))
      id = data[0]["id"]

      index_new_topic(id, payload)
      return success()

   def get_topic_info(id, token):
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")
      
      if not validate_moderation(verify["user"]["role"]):
         raise ForbiddenError("Không có quyền truy cập")
      
      sql = """
      SELECT 
         t.topic_id AS id,
         t.slug,
         t.name,
         t.description,
         t.cover_url AS cover,

         (
            SELECT COUNT(*)
            FROM articles ar
            WHERE ar.topic_id = t.topic_id
         ) AS posts_count,

         (
            SELECT json_agg(
               json_build_object(
                  'id', li.link_id,
                  'title', li.title,
                  'url', li.url
               )
            )
            FROM topic_links li
            WHERE li.topic_id = t.topic_id
         ) AS links

      FROM topics t
      WHERE t.topic_id = %s;
      """
      data = db_query(sql, (id,))
      if not data:
         raise NotFoundError("Topic không tồn tại")
      return success(data[0])
   
   def edit_topic(id, payload: dict, token):
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")
      
      if not validate_moderation(verify["user"]["role"]):
         raise ForbiddenError("Không có quyền truy cập")
      
      sql = """
      UPDATE topics
      SET
         slug = COALESCE(%s, slug),
         name = COALESCE(%s, name),
         description = COALESCE(%s, description),
         cover_url = COALESCE(%s, cover_url),
         updated_at = now()
      WHERE topic_id = %s
      """

      slug = payload.get("slug", slugify(payload.get("name")))
      name = payload.get("name")
      description = payload.get("description")
      cover_url = payload.get("cover_url")
 
      try:
         db_query(sql, (slug, name, description, cover_url, id), fetch=False)
      except UniqueViolation:
         raise InvalidContentError("Slug đã được sử dụng, vui lòng dùng slug khác")
      except Exception:
         raise NotFoundError("Topic không tồn tại")
      
      update_topic(id, payload)
      
      return success()
   
   def delete_topic(id, token):
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")
      
      if not validate_moderation(verify["user"]["role"]):
         raise ForbiddenError("Không có quyền truy cập")
      
      sql = """
      DELETE FROM topics
      WHERE topic_id = %s
      """

      db_query(sql, (id,), fetch=False)

      try:
         delete_topic(id)
      except:
         pass
      
      return success()
   
   def get_topic_posts(id, limit, offset, token):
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
      WHERE ar.topic_id = %s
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
      data = db_query(sql, (id, limit, (offset - 1) * limit))
      return success({
         "count": len(data),
         "posts": data
      })
   
   def add_link_topic(id, payload, token):
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")
      
      if not validate_moderation(verify["user"]["role"]):
         raise ForbiddenError("Không có quyền truy cập")
      
      if not validate_link_topic(payload):
         raise InvalidContentError
      
      sql = """
      INSERT INTO topic_links
         (topic_id, name, description)
      VALUES
         (%s, %s, %s)
      """

      title = payload["title"]
      url = payload["url"]

      try:
         db_query(sql, (id, title, url), fetch=False)
         return success()
      except:
         raise NotFoundError("Topic không tồn tại")
      
   def edit_link_topic(id, payload, token):
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")
      
      if not validate_moderation(verify["user"]["role"]):
         raise ForbiddenError("Không có quyền truy cập")
      
      sql = """
      UPDATE topic_links
      SET
         title = COALESCE(%s, title),
         url = COALESCE(%s, url)
      WHERE link_id = %s
      """

      title = payload["title"]
      url = payload["url"]

      try:
         db_query(sql, (title, url, id), fetch=False)
         return success()
      except:
         raise NotFoundError("Liên kết không tồn tại")
      
   def delete_link_topic(id, token):
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")
      
      if not validate_moderation(verify["user"]["role"]):
         raise ForbiddenError("Không có quyền truy cập")
      
      sql = """
      DELETE FROM topic_links
      WHERE link_id = %s
      """

      db_query(sql, (id,), fetch=False)
      return success()