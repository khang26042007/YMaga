from fastapi import APIRouter, Request, Response
from modules.dashboard.AuthService import AuthService
from modules.dashboard.TopicService import TopicService
from modules.dashboard.PostService import PostService
from modules.dashboard.CommentService import CommentService
from modules.dashboard.AccountService import AccountService

router = APIRouter(prefix="/admin")

@router.post("/login")
async def login(req: Request, res: Response):
    payload = await req.json()
    return AuthService.login_service(payload, res)

@router.get("/verify")
async def verify(req: Request, res: Response):
    token = req.cookies.get("admin-access-token")
    return AuthService.verify_service(res, token)

@router.get("/topics")
async def get_topic_list(req: Request):
    token = req.cookies.get("admin-access-token")
    return TopicService.get_topic_list(token)

@router.post("/topic")
async def create_topic(req: Request):
    payload = await req.json()
    token = req.cookies.get("admin-access-token")
    return TopicService.create_topic(payload, token)

@router.get("/topic/{id}")
async def get_topic_info(id, req: Request):
    token = req.cookies.get("admin-access-token")
    return TopicService.get_topic_info(id, token)

@router.put("/topic/{id}")
async def edit_topic(id, req: Request):
    payload = await req.json()
    token = req.cookies.get("admin-access-token")
    return TopicService.edit_topic(id, payload, token)

@router.delete("/topic/{id}")
async def delete_topic(id, req: Request):
    token = req.cookies.get("admin-access-token")
    return TopicService.delete_topic(id, token)

@router.get("/topic/{id}/posts")
async def get_topic_posts(id, req: Request):
    token = req.cookies.get("admin-access-token")
    return TopicService.get_topic_posts(id, token)

@router.post("/topic/{id}/add-link")
async def add_link_topic(id, req: Request):
    payload = await req.json()
    token = req.cookies.get("admin-access-token")
    return TopicService.add_link_topic(id, payload, token)

@router.put("/topic-link/{id}")
async def add_link_topic(id, req: Request):
    payload = await req.json()
    token = req.cookies.get("admin-access-token")
    return TopicService.add_link_topic(id, payload, token)

@router.delete("/topic-link/{id}")
async def delete_link_topic(id, req: Request):
    token = req.cookies.get("admin-access-token")
    return TopicService.delete_link_topic(id, token)

@router.get("/posts")
async def get_posts_list(req: Request):
    token = req.cookies.get("admin-access-token")
    return PostService.get_posts_list(token)

@router.post("/post")
async def create_post(req: Request):
    payload = await req.json()
    token = req.cookies.get("admin-access-token")
    return PostService.create_post(payload, token)

@router.get("/post/{id}")
async def get_post_info(id, req: Request):
    token = req.cookies.get("admin-access-token")
    return PostService.get_post_info(id, token)

@router.put("/post/{id}")
async def edit_post(id, req: Request):
    payload = await req.json()
    token = req.cookies.get("admin-access-token")
    return PostService.edit_post(id, payload, token)

@router.delete("/post/{id}")
async def delete_post(id, req: Request):
    token = req.cookies.get("admin-access-token")
    return PostService.delete_post(id, token)

@router.get("/flagged-comments")
async def get_flagged_comments(req: Request):
    token = req.cookies.get("admin-access-token")
    return CommentService.get_flagged_comments(token)

@router.put("/comment-moderate/{id}")
async def moderate_comment(id, req: Request):
    payload = await req.json()
    token = req.cookies.get("admin-access-token")
    return CommentService.moderate_comment(id, payload, token)

@router.get("/users")
async def moderator_list(req: Request):
    token = req.cookies.get("admin-access-token")
    return AccountService.moderator_list(token)

@router.post("/user")
async def create_moderator(req: Request):
    payload = await req.json()
    token = req.cookies.get("admin-access-token")
    return AccountService.create_moderator(payload, token)

@router.put("/user")
async def edit_moderator_role(req: Request):
    payload = await req.json()
    token = req.cookies.get("admin-access-token")
    return AccountService.edit_moderator_role(payload, token)