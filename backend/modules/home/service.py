from core.dependencies import db_query
from shared.response import *

class Home:
   
   def get_featured():
      sql = """
      SELECT 
         ar.article_id AS id, ar.slug, ar.title, ar.subtitle,
         ar.cover_url AS cover,
         ar.updated_at AS timestamp,
         (
            SELECT COUNT(*)
            FROM liked_article la
            WHERE la.article_id = ar.article_id
         ) AS like_count,
         json_build_object(
            'topic_id', t.topic_id,
            'slug', t.slug,
            'name', t.name
         ) AS topic
      FROM articles ar
      JOIN topics t ON t.topic_id = ar.topic_id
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
         ar.article_id AS id, ar.slug, ar.title, ar.subtitle, 
         ar.cover_url AS cover, 
         ar.updated_at AS timestamp,
         (
            SELECT COUNT(*)
            FROM liked_article la
            WHERE la.article_id = ar.article_id
         ) AS like_count,
         json_build_object(
            'topic_id', t.topic_id,
            'slug', t.slug,
            'name', t.name
         ) AS topic
      FROM articles ar
      JOIN topics t ON t.topic_id = ar.topic_id
      ORDER BY ar.updated_at DESC
      LIMIT 20
      """
      data = db_query(sql)
      return success({
         "posts": data
      })
   
   def get_topics():
      sql = """
      SELECT 
         t.topic_id AS id, t.slug, t.name, t.description,
         t.cover_url AS cover,
         (
            SELECT COUNT(*)
            FROM articles ar
            WHERE ar.topic_id = t.topic_id
         ) AS post_count
      FROM topics t
      ORDER BY post_count DESC
      """
      data = db_query(sql)
      return success({
         "topics": data
      })