from core.dependencies import *
from core.exceptions import *
from shared.response import *
from shared.validator import *
import requests
import os
from dotenv import load_dotenv
load_dotenv()

moderation_url = os.getenv("AI_SERVICE_URL")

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
      WHERE cmt.article_id = %s AND cmt.status = 'allow'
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
      
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")

      content = payload["content"] if "content" in payload else None
      rating = payload["rating"] if "rating" in payload else 0
      img_url = payload["img_url"] if "img_url" in payload else None

      payload = {
         "text": content,
         # "image_path": img_url
      }

      res = requests.post(moderation_url, json=payload).json()
      if res["status"] == "ok":
         action = res["final_action"]
      else:
         action = "review"

      data = db_query(
         """
         INSERT INTO article_comments
            (article_id, username, content, rating, img_url, edited, status)
         VALUES
            (%s, %s, %s, %s, %s, 'false', %s)
         RETURNING id AS comment_id, created_at AS timestamp;
         """, 
         (id, verify["user"], content, rating, img_url, action)
      )

      if res["status"] == "ok":
         moderation_response = {
            "cmt_id": data[0]["comment_id"],
            "text_score": res["text_result"]["score"],
            "text_action": res["text_result"]["action"],
            "text_label": res["text_result"]["label"],
            "image_score": res["image_result"]["score"],
            "image_action": res["image_result"]["action"],
            "image_label": res["image_result"]["label"],
            "final_action": res["final_action"], 
            "final_reason": res["final_reason"],
            "text_threshold_review": res["text_result"]["threshold_review"], 
            "text_threshold_block": res["text_result"]["threshold_block"], 
            "image_nsfw_threshold_review": res["image_branches"]["nsfw"]["threshold_review"], 
            "image_nsfw_threshold_block": res["image_branches"]["nsfw"]["threshold_block"], 
            "image_ocr_threshold_review": res["image_branches"]["ocr_toxic_text"]["threshold_review"], 
            "image_ocr_threshold_block": res["image_branches"]["ocr_toxic_text"]["threshold_block"],
            "image_violence_threshold_review": res["image_branches"]["action_violence"]["threshold_review"],
            "image_violence_threshold_block": res["image_branches"]["action_violence"]["threshold_block"]
         }
         cols = moderation_response.keys()
         vals = moderation_response.values()
         db_query(
            f"""
            INSERT INTO articles_moderation ({', '.join(cols)})
            VALUES ({', '.join(['%s'] * len(cols))})
            """, 
            list(vals),
            fetch=False
         )

      if action == "allow":
         return success(data[0])
      elif action == "review":
         raise PendingModerationError("Bình luận của bạn đang được kiểm duyệt trước khi đăng tải.")
      else:
         raise ForbiddenError("Bình luận của bạn bị chặn do vi phạm Tiêu chuẩn cộng đồng.")
   
   def edit_comment(id, payload, token):
      try:
         verify = get_current_user(token)
      except:
         raise AuthError("Lỗi xác thực")

      cmt_id = payload["cmt_id"] if "cmt_id" in payload else None
      content = payload["content"] if "content" in payload else None
      rating = payload["rating"] if "rating" in payload else None
      img_url = payload["img_url"] if "img_url" in payload else None

      payload = {
         "comment_id": cmt_id,
         "text": content,
         # "image_path": img_url
      }

      res = requests.post(moderation_url, json=payload).json()
      if res["status"] == "ok":
         action = res["final_action"]
      else:
         action = "review"

      try:
         db_query(
            """
            UPDATE article_comments cmt
            SET content = COALESCE(u.content, cmt.content),
               rating = COALESCE(u.rating::int, cmt.rating::int),
               img_url = COALESCE(u.img_url, cmt.img_url),
               edited = TRUE,
               updated_at = now(),
               status = u.status
            FROM (VALUES (%s, %s, %s, %s)) AS u(content, rating, img_url, status)
            WHERE cmt.id = %s AND cmt.article_id = %s AND cmt.username = %s
            """,
            (content, rating, img_url, action, cmt_id, id, verify["user"]), 
            fetch=False
         )
      except:
         raise NotFoundError("Bình luận không tồn tại")
      
      try:
         if res["status"] == "ok":
            moderation_response = {
               "cmt_id": res["comment_id"],
               "text_score": res["text_result"]["score"],
               "text_action": res["text_result"]["action"],
               "text_label": res["text_result"]["label"],
               "image_score": res["image_result"]["score"],
               "image_action": res["image_result"]["action"],
               "image_label": res["image_result"]["label"],
               "final_action": res["final_action"], 
               "final_reason": res["final_reason"],
               "text_threshold_review": res["text_result"]["threshold_review"], 
               "text_threshold_block": res["text_result"]["threshold_block"], 
               "image_nsfw_threshold_review": res["image_branches"]["nsfw"]["threshold_review"], 
               "image_nsfw_threshold_block": res["image_branches"]["nsfw"]["threshold_block"], 
               "image_ocr_threshold_review": res["image_branches"]["ocr_toxic_text"]["threshold_review"], 
               "image_ocr_threshold_block": res["image_branches"]["ocr_toxic_text"]["threshold_block"],
               "image_violence_threshold_review": res["image_branches"]["action_violence"]["threshold_review"],
               "image_violence_threshold_block": res["image_branches"]["action_violence"]["threshold_block"]
            }
            cols = moderation_response.keys()
            vals = moderation_response.values()

            sql = f"""
            UPDATE articles_moderation
            SET {", ".join([f"{k} = %s" for k in cols])}
            WHERE cmt_id = %s
            """
            params = list(vals) + [cmt_id]

            db_query(
               sql, params,
               fetch=False
            )
      except:
         pass

      if action == "allow":
         return success()
      elif action == "review":
         raise PendingModerationError("Bình luận của bạn đang được kiểm duyệt trước khi đăng tải.")
      else:
         raise ForbiddenError("Bình luận của bạn bị chặn do vi phạm Tiêu chuẩn cộng đồng.")
      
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