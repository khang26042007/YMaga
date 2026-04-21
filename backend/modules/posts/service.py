from core.dependencies import *
from core.exceptions import *
from shared.response import *
from shared.validator import *

class PostService:
   
   def get_post(id):
      sql = """
      SELECT 
         ar.article_id,
         ar.slug,
         ar.title,
         ar.subtitle,
         ar.body,
         ar.cover_url AS cover,
         ar.tags,
         ar.published_at AS timestamp,

         json_build_object(
            'topic_id', t.topic_id,
            'slug', t.slug,
            'name', t.name,
            'description', t.description,
            'cover', t.cover_url
         ) AS topic

         FROM articles ar
         JOIN topics t ON t.topic_id = ar.topic_id
         WHERE ar.status = 'published'
      """
      data = db_query(sql, (id,))
      if data:
         return success(data[0])
      else:
         raise NotFoundError("Bài viết không tồn tại")
   
   def get_comments(id):
      sql = """
      SELECT 
         cmt.id AS comment_id, 
         cmt.content,
         cmt.edited,
         cmt.rating,
         cmt.img_url,
         cmt.updated_at AS timestamp,
         u.username, u.display_name
      FROM article_comments cmt
      JOIN articles ar 
         ON cmt.article_id = ar.article_id 
         AND ar.status = 'published'
      JOIN users u ON cmt.username = u.username
      WHERE cmt.article_id = %s
      ORDER BY cmt.updated_at DESC
      """
      data = db_query(sql, (id,))
   
      if data:
         rating_sum = [item["rating"] if "rating" in item else 0 for item in data]
         avg_rating = round(sum(rating_sum) / len(data), 1) if len(data) else 0
         return success({
            "count": len(data),
            "avg_rating": avg_rating,
            "comments": data
         })
      else:
         raise NotFoundError("Bài viết không tồn tại")
   
   def post_comment(id, payload, token):
      if not validate_comment(payload):
         raise InvalidContentError

      sql = """
      INSERT INTO article_comments
         (article_id, username, content, rating, img_url, edited, status)
      VALUES
         (%s, %s, %s, %s, %s, 'false', 'allow')
      RETURNING id AS comment_id, created_at AS timestamp;
      """
      
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")

      content = payload["content"]
      rating = payload["rating"] if "rating" in payload else None
      img_url = payload["img_url"] if "rating" in payload else None

      # kiểm duyệt ở đây
      # raise error

      data = db_query(sql, (id, verify["user"], content, rating, img_url))
      return success(data[0])
   
   def edit_comment(id, payload, token):
      sql = """
      UPDATE article_comments cmt
      SET content = COALESCE(u.content, cmt.content),
         rating = COALESCE(u.rating::int, cmt.rating::int),
         img_url = COALESCE(u.img_url, cmt.img_url),
         edited = TRUE,
         updated_at = now()
      FROM (VALUES (%s, %s, %s)) AS u(content, rating, img_url)
      WHERE cmt.id = %s AND cmt.article_id = %s AND cmt.username = %s
      """
      
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")
      
      try:
         cmt_id = payload["cmt_id"] if "cmt_id" in payload else None
         content = payload["content"] if "content" in payload else None
         rating = payload["rating"] if "rating" in payload else None
         img_url = payload["img_url"] if "img_url" in payload else None

         db_query(sql, (content, rating, img_url, cmt_id, id, verify["user"]), fetch=False)
         return success()
      except:
         raise NotFoundError("Bình luận không tồn tại")
      
   def delete_comment(post_id, cmt_id, token):
      sql = """
      DELETE FROM article_comments
      WHERE article_id = %s AND id = %s AND username = %s
      """
      
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")
         
      try:
         db_query(sql, (post_id, cmt_id, verify["user"]), fetch=False)
         return success()
      except:
         raise NotFoundError("Bình luận không tồn tại")
      
   def favorite_status(id, token):
      verify = optional_user(token)

      if not verify:
         sql = """
         SELECT COUNT(*) AS like_count
         FROM liked_article
         WHERE article_id = %s
         """
         data = db_query(sql, (id,))

      else:
         sql = """
         SELECT 
            (
               SELECT COUNT(*)
               FROM liked_article
               WHERE article_id = %s
            ) AS like_count,

            EXISTS(
               SELECT 1
               FROM liked_article
               WHERE username = %s
               AND article_id = %s
            ) AS favorite
         """
         data = db_query(sql, (id, verify["user"], id))

      return success(data[0])
   
   def update_favorite(id, token):
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")
      
      status_sql = """
      SELECT EXISTS(
         SELECT 1
         FROM liked_article
         WHERE username = %s
         AND article_id = %s
      ) AS favorite
      """
      favorite = db_query(status_sql, (verify["user"], id))[0]["favorite"]
      if not favorite:
         db_query(
            """
            INSERT INTO liked_article
            (article_id, username, liked_at)
            VALUES (%s, %s, now())
            """,
            (id, verify["user"]),
            fetch=False
         )
      else:
         db_query(
            """
            DELETE FROM liked_article
            WHERE article_id=%s
            AND username=%s
            """,
            (id, verify["user"]),
            fetch=False
         )

      data = db_query(
         """
         SELECT
            (
            SELECT COUNT(*)
            FROM liked_article
            WHERE article_id=%s
            ) AS like_count,

            EXISTS(
            SELECT 1
            FROM liked_article
            WHERE username=%s
            AND article_id=%s
            ) AS favorite
         """,
         (id, verify["user"], id)
      )

      return success(data[0])
   
   def comment_reports(payload, token):
      if not validate_comment_report(payload):
         raise InvalidContentError
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")

      sql = """
      INSERT INTO article_comments_report
         (cmt_id, reason, username)
      VALUES
         (%s, %s, %s)
      ON CONFLICT (cmt_id, username) DO NOTHING
      RETURNING id
      """

      id = payload["comment_id"]
      reason = payload["reason"]

      try:
         db_query(sql, (id, reason, verify["user"]))
         return success()
      except:
         raise NotFoundError("Bình luận không tồn tại")