from fastapi import APIRouter, Request
from core.exceptions import FileNotSupportError
from modules.upload.service import FileService

router = APIRouter(prefix="/file-upload")

@router.post("")
async def file_upload(req: Request):
    binary = await req.body()
    content_type = req.headers.get("content-type")

    if "image/" not in content_type:
        raise FileNotSupportError("Định dạng file không được hỗ trợ")
    
    token = req.cookies.get("access-token")
    return FileService.upload(binary, content_type, token)