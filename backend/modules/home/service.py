from core.dependencies import db_query
from shared.response import *

class Home:
   
   def get_featured():
      sql = """
      SELECT 
         article_id, slug, title, subtitle,
         cover_url AS cover,
         updated_at AS timestamp,
         (
            SELECT COUNT(*)
            FROM liked_article la
            WHERE la.article_id = articles.article_id
         ) AS like_count
      FROM articles
      ORDER BY like_count DESC
      LIMIT 10;
      """
      data = db_query(sql)
      return success({
         "posts": data
      })
   
   def get_latest():
      sql = """
      SELECT 
         article_id, slug, title, subtitle, 
         cover_url AS cover, updated_at AS timestamp,
         (
            SELECT COUNT(*)
            FROM liked_article la
            WHERE la.article_id = articles.article_id
         ) AS like_count
      FROM articles
      ORDER BY updated_at DESC
      LIMIT 20
      """
      data = db_query(sql)
      return success({
         "posts": data
      })