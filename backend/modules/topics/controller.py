from fastapi import APIRouter, Request
from modules.topics.service import TopicService

router = APIRouter(prefix="/topic")

@router.get("/{id}")
def get_topic(id):
    return TopicService.get_topic(id)

@router.get("/{id}/posts")
def get_posts(id, limit: int, offset: int):
    return TopicService.get_posts(id, limit, offset)

@router.get("/{id}/ratings")
def get_ratings(id, req: Request):
    token = req.cookies.get("access-token")
    return TopicService.get_ratings(id, token)

@router.post("/{id}/rating")
async def post_rating(id, req: Request):
    payload = await req.json()
    token = req.cookies.get("access-token")
    return TopicService.post_rating(id, payload, token)

@router.get("/{id}/favorite")
def favorite_status(id, req: Request):
    token = req.cookies.get("access-token")
    return TopicService.favorite_status(id, token)

@router.post("/{id}/update-favorite")
def update_favorite(id, req: Request):
    token = req.cookies.get("access-token")
    return TopicService.update_favorite(id, token)