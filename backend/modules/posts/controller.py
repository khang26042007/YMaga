from fastapi import APIRouter, Request
from modules.posts.service import PostService

router = APIRouter(prefix="/post")

@router.get("/{id}")
def get_post(id):
    return PostService.get_post(id)

@router.get("/{id}/comments")
def get_comments(id, limit: int, offset: int):
    return PostService.get_comments(id, limit, offset)

@router.post("/{id}/comment")
async def post_comment(id, req: Request):
    payload = await req.json()
    token = req.cookies.get("access-token")
    return PostService.post_comment(id, payload, token)

@router.put("/{id}/comment")
async def edit_comment(id, req: Request):
    payload = await req.json()
    token = req.cookies.get("access-token")
    return PostService.edit_comment(id, payload, token)

@router.delete("/{id}/comment/{cmt_id}")
async def delete_comment(id, cmt_id, req: Request):
    token = req.cookies.get("access-token")
    return PostService.delete_comment(id, cmt_id, token)

@router.get("/{id}/favorite")
async def favorite_status(id, req: Request):
    token = req.cookies.get("access-token")
    return PostService.favorite_status(id, token)

@router.post("/{id}/update-favorite")
async def update_favorite(id, req: Request):
    token = req.cookies.get("access-token")
    return PostService.update_favorite(id, token)

@router.post("/report-comment")
async def comment_reports(req: Request):
    payload = await req.json()
    token = req.cookies.get("access-token")
    return PostService.comment_reports(payload, token)