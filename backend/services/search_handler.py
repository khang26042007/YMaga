from core.dependencies import db_query
from dotenv import load_dotenv
import os
from elasticsearch import Elasticsearch, helpers
from shared.text_process import remove_accents

load_dotenv()

es = Elasticsearch(
    os.getenv("SEARCH_API_URL"),
    basic_auth=(
        os.getenv("SEARCH_API_USER"), 
        os.getenv("SEARCH_API_PASSWORD")
    ),
    verify_certs=False
)

articles_index_body = {
    "settings": {
        "analysis": {
            "analyzer": {
                "my_vi_analyzer": {
                    "tokenizer": "vi_tokenizer",
                    "filter": [
                        "lowercase",
                        "ascii_folding"
                    ]
                },
                "vi_no_diacritic": {
                    "tokenizer": "standard",
                    "filter": [
                        "lowercase",
                        "asciifolding"
                    ]
                }
            },
            "filter": {
                "ascii_folding": {
                    "type": "asciifolding",
                    "preserve_original": True
                }
            }
        }
    },
    "mappings": {
        "properties": {
            "title": {
                "type": "text",
                "analyzer": "my_vi_analyzer",
                "fields": {
                    "single": {
                        "type": "text",
                        "analyzer": "simple"
                    },
                    "no_diacritic": {
                        "type": "text",
                        "analyzer": "vi_no_diacritic"
                    }
                }
            },
            "subtitle": {
                "type": "text",
                "analyzer": "my_vi_analyzer",
                "fields": {
                    "single": {
                        "type": "text",
                        "analyzer": "simple"
                    },
                    "no_diacritic": {
                        "type": "text",
                        "analyzer": "vi_no_diacritic"
                    }
                }
            },
            "tags": {
                "type": "keyword"
            },
            "tags_ascii": {
                "type": "keyword"
            }
        }
    }
}

topics_index_body = {
    "settings": {
        "analysis": {
            "analyzer": {
                "my_vi_analyzer": {
                    "tokenizer": "vi_tokenizer",
                    "filter": [
                        "lowercase",
                        "ascii_folding"
                    ]
                },
                "vi_no_diacritic": {
                    "tokenizer": "standard",
                    "filter": [
                        "lowercase",
                        "asciifolding"
                    ]
                }
            },
            "filter": {
                "ascii_folding": {
                    "type": "asciifolding",
                    "preserve_original": True
                }
            }
        }
    },
    "mappings": {
        "properties": {
            "name": {
                "type": "text",
                "analyzer": "my_vi_analyzer",
                "fields": {
                    "single": {
                        "type": "text",
                        "analyzer": "simple"
                    },
                    "no_diacritic": {
                        "type": "text",
                        "analyzer": "vi_no_diacritic"
                    }
                }
            },
            "description": {
                "type": "text",
                "analyzer": "my_vi_analyzer",
                "fields": {
                    "single": {
                        "type": "text",
                        "analyzer": "simple"
                    },
                    "no_diacritic": {
                        "type": "text",
                        "analyzer": "vi_no_diacritic"
                    }
                }
            }
        }
    }
}

def fetch_data():
    posts_data = db_query(
    """
    SELECT 
        ar.article_id,
        ar.slug,
        ar.title,
        ar.subtitle,
        ar.cover_url AS cover,
        ar.tags,
        ar.published_at AS timestamp,
        ar.status
    FROM articles ar
    """
    )

    topics_data = db_query(
    """
    SELECT 
        t.topic_id AS id,
        t.slug,
        t.name,
        t.description,
        t.cover_url AS cover
    FROM topics t
    """
    )

    for post in posts_data:
        yield {
            "_op_type": "create",  # tránh overwrite
            "_index": "articles",
            "_id": post["article_id"],
            "_source": {
                "slug": post["slug"],
                "title": post["title"],
                "subtitle": post["subtitle"],
                "cover": post["cover"],
                "tags": post["tags"],
                "timestamp": post["timestamp"],
                "status": post["status"]
            }
        }

    for topic in topics_data:
        yield {
            "_op_type": "create",  # tránh overwrite
            "_index": "topics",
            "_id": topic["id"],
            "_source": {
                "slug": topic["slug"],
                "name": topic["name"],
                "description": topic["description"],
                "cover": topic["cover"]
            }
        }

def init_search():
    es.indices.create(index="articles", body=articles_index_body, ignore=400)
    es.indices.create(index="topics", body=topics_index_body, ignore=400)
    for ok, item in helpers.streaming_bulk(
        es,
        fetch_data(),
        raise_on_error=False
    ):
        if not ok:
            status = list(item.values())[0]["status"]
            if status == 409:
                continue  # bỏ qua trùng id
            else:
                print("Error:", item)

    print("Ready to search")

def post_query(query: str):
    if len(query.split()) == 1:
        if query.isascii():
            title_match = {
                "multi_match": {
                    "query": query,
                    "fields": [
                        "title.no_diacritic^2", "subtitle.no_diacritic^1.5"
                    ]
                }
            }
        else:
            title_match = {
                "multi_match": {
                    "query": query,
                    "fields": [
                        "title.single^2", "subtitle.single^1.5"
                    ]
                }
            }
    else:
        title_match = {
            "multi_match": {
                "query": query,
                "fields": ["title^2", "subtitle^1.5"],
                "fuzziness": "AUTO"
            }
        }

    tag_match = {
        "term": {
            "tags": {
                "value": query,
                "boost": 2.5
            }
        }
    }

    tag_ascii_match = {
        "term": {
            "tags_ascii": {
                "value": query,
                "boost": 2.5
            }
        }
    }

    return title_match, tag_match, tag_ascii_match

def topic_query(query: str):
    if len(query.split()) == 1:
        if query.isascii():
            return {
                "multi_match": {
                    "query": query,
                    "fields": [
                        "name.no_diacritic^2", "description.no_diacritic^1.5"
                    ]
                }
            }
        else:
            return {
                "multi_match": {
                    "query": query,
                    "fields": [
                        "name.single^2", "description.single^1.5"
                    ]
                }
            }
    else:
        return {
            "multi_match": {
                "query": query,
                "fields": [
                    "name^2", "description^1.5"
                ],
                "fuzziness": "AUTO"
            }
        }

def user_search_posts(query: str):
    title_match, tag_match, tag_ascii_match = post_query(query)

    res = es.search(
        _source=["slug", "title", "subtitle", "cover", "timestamp"],
        index="articles",
        query={
            "bool": {
                "should": [
                    title_match,
                    tag_match,
                    tag_ascii_match
                ],
                "filter": [
                    {"term": {"status": "published"}}
                ],
                "minimum_should_match": 1
            }
        }
    )

    return [
        {
            "id": item["_id"],
            **item["_source"]
        }
        for item in res["hits"]["hits"]
    ]

def admin_search_posts(query: str):
    title_match, tag_match = post_query(query)

    res = es.search(
        _source=["slug", "title", "subtitle", "cover", "timestamp"],
        index="articles",
        query={
            "bool": {
                "should": [
                    title_match,
                    tag_match
                ],
                "minimum_should_match": 1
            }
        }
    )

    return [
        {
            "id": item["_id"],
            **item["_source"]
        }
        for item in res["hits"]["hits"]
    ]

def search_topics(query: str):
    match_query = topic_query(query)

    res = es.search(
        _source=["slug", "name", "description", "cover"],
        index="topics",
        query=match_query
    )

    return [
        {
            "id": item["_id"],
            **item["_source"]
        }
        for item in res["hits"]["hits"]
    ]

def index_new_topic(id, payload: dict):
    doc = {
        "slug": payload.get("slug"),
        "name": payload.get("name"),
        "description": payload.get("description"),
        "cover": payload.get("cover")
    }

    es.index(
        index="topics",
        id=id,
        document=doc
    )

def index_new_post(id, payload: dict):
    doc = {
        "slug": payload.get("slug"),
        "title": payload.get("title"),
        "subtitle": payload.get("subtitle"),
        "cover": payload.get("cover"),
        "tags": payload.get("tags"),
        "timestamp": payload.get("published_at"),
        "status": payload.get("status")
    }

    es.index(
        index="articles",
        id=id,
        document=doc
    )

def update_topic(id, payload: dict):
    update_doc = {}

    slug = payload.get("slug")
    if slug is not None:
        update_doc["slug"] = slug

    name = payload.get("name")
    if name is not None:
        update_doc["name"] = name

    description = payload.get("description")
    if description is not None:
        update_doc["description"] = description

    cover = payload.get("cover")
    if cover is not None:
        update_doc["cover"] = cover

    if update_doc:
        es.update(
            index="topics",
            id=id,
            document=update_doc
        )

def update_post(id, payload: dict):
    update_doc = {}

    slug = payload.get("slug")
    if slug is not None:
        update_doc["slug"] = slug

    title = payload.get("title")
    if title is not None:
        update_doc["title"] = title

    subtitle = payload.get("subtitle")
    if subtitle is not None:
        update_doc["subtitle"] = subtitle

    cover = payload.get("cover")
    if cover is not None:
        update_doc["cover"] = cover

    tags = payload.get("tags")
    if tags is not None:
        update_doc["tags"] = tags
        update_doc["tags_ascii"] = [remove_accents(t) for t in tags]

    timestamp = payload.get("published_at")
    if timestamp is not None:
        update_doc["timestamp"] = timestamp

    status = payload.get("status")
    if status is not None:
        update_doc["status"] = status

    if update_doc:
        es.update(
            index="articles",
            id=id,
            doc=update_doc
        )

def delete_topic(id):
    es.delete(
        index="topics",
        id=id
    )

def delete_post(id):
    es.delete(
        index="articles",
        id=id
    )
