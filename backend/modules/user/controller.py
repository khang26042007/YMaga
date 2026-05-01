from fastapi import APIRouter, Request, Response
from modules.user.service import UserService

router = APIRouter(prefix="/user")

@router.post("/login")
async def login(req: Request, res: Response):
    payload = await req.json()
    return UserService.login_service(payload, res)

@router.post("/register")
async def register(req: Request):
    payload = await req.json()
    return UserService.register_service(payload)

@router.get("/verify")
async def verify(req: Request, res: Response):
    token = req.cookies.get("access-token")
    return UserService.verify_service(res, token)

@router.get("/logout")
async def logout(res: Response):
    return UserService.logout(res)

@router.post("/password-change")
async def password_change(req: Request, res: Response):
    payload = await req.json()
    cookies = req.cookies
    return UserService.password_change_service(res, payload, cookies)

@router.post("/edit")
async def user_edit(req: Request, res: Response):
    payload = await req.json()
    cookies = req.cookies
    return UserService.user_edit(res, payload, cookies)

@router.get("/liked-topics")
async def liked_topics(limit: int, offset: int, req: Request):
    token = req.cookies.get("access-token")
    return UserService.liked_topics(limit, offset, token)

@router.get("/liked-posts")
async def liked_posts(limit: int, offset: int, req: Request):
    token = req.cookies.get("access-token")
    return UserService.liked_posts(limit, offset, token)