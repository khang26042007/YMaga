from core.dependencies import *
from core.exceptions import *
from shared.response import *
from shared.validator import *
from services.search_handler import user_search_posts, search_topics

class SearchService:
   
   def query_result(query):
      if not query:
         raise InvalidContentError
      
      topic_res = search_topics(query)
      post_res = user_search_posts(query)
      
      return success({
         "topics": {
            "count": len(topic_res),
            "result": topic_res
         },
         "posts": {
            "count": len(post_res),
            "result": post_res
         }
      })