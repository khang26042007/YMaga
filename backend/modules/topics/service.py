from core.dependencies import *
from core.exceptions import *
from shared.response import *
from shared.validator import *

class TopicService:
   
   def get_topic(id):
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
      return success(data[0])
   
   def get_posts(id, limit, offset):
      sql = """
      SELECT
         ar.article_id   AS id,
         ar.slug,
         ar.title,
         ar.subtitle,
         ar.cover_url    AS cover,
         ar.published_at AS "timestamp",
         COUNT(la.article_id) AS like_count
      FROM articles ar
      LEFT JOIN liked_article la
         ON la.article_id = ar.article_id
      WHERE ar.topic_id = %s
      AND ar.status = 'published'
      GROUP BY
         ar.article_id,
         ar.slug,
         ar.title,
         ar.subtitle,
         ar.cover_url,
         ar.published_at
      LIMIT %s OFFSET %s;
      """
      data = db_query(sql, (id, limit, (offset - 1) * limit))
      return success({
         "posts": data
      })
   
   def get_ratings(id, token):
      verify = optional_user(token)
      if verify:
         sql = """
         SELECT
            COUNT(*) OVER ()        AS count,
            AVG(rating) OVER ()     AS avg_rating,
            rating                  AS your_rating
         FROM topic_ratings
         WHERE topic_id = %s
         AND username = %s;
         """
         data = db_query(sql, (id, verify["user"]))
      else:
         sql = """
         SELECT
            COUNT(*) AS count,
            COALESCE(AVG(rating), 0) AS avg_rating
         FROM topic_ratings
         WHERE topic_id = %s;
         """
         data = db_query(sql, (id,))
      return success(data[0])
   
   def post_rating(id, payload, token):
      if not validate_rating(payload):
         raise InvalidContentError

      sql = """
      INSERT INTO topic_ratings
         (topic_id, username, rating, edited)
      VALUES
         (%s, %s, %s, 'false')
      ON CONFLICT (topic_id, username)
      DO UPDATE SET 
         rating = EXCLUDED.rating,
         edited = TRUE
      """
      
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")

      rating = payload["rating"]

      db_query(sql, (id, verify["user"], rating), fetch=False)
      return success()
   
   def favorite_status(id, token):
      verify = optional_user(token)

      if not verify:
         sql = """
         SELECT COUNT(*) AS like_count
         FROM liked_topic
         WHERE topic_id = %s
         """
         data = db_query(sql, (id,))

      else:
         sql = """
         SELECT 
            (
               SELECT COUNT(*)
               FROM liked_topic
               WHERE topic_id = %s
            ) AS like_count,

            EXISTS(
               SELECT 1
               FROM liked_topic
               WHERE username = %s
               AND topic_id = %s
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
         FROM liked_topic
         WHERE username = %s
         AND topic_id = %s
      ) AS favorite
      """
      favorite = db_query(status_sql, (verify["user"], id))[0]["favorite"]
      if not favorite:
         db_query(
            """
            INSERT INTO liked_topic
            (topic_id, username, liked_at)
            VALUES (%s, %s, now())
            """,
            (id, verify["user"]),
            fetch=False
         )
      else:
         db_query(
            """
            DELETE FROM liked_topic
            WHERE topic_id = %s
            AND username = %s
            """,
            (id, verify["user"]),
            fetch=False
         )

      data = db_query(
         """
         SELECT
            (
            SELECT COUNT(*)
            FROM liked_topic
            WHERE topic_id = %s
            ) AS like_count,

            EXISTS(
            SELECT 1
            FROM liked_topic
            WHERE username = %s
            AND topic_id = %s
            ) AS favorite
         """,
         (id, verify["user"], id)
      )

      return success(data[0])