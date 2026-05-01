from fastapi import APIRouter
from modules.search.service import SearchService

router = APIRouter(prefix="/search")

@router.get("/query")
def get_topic(keyword: str):
    return SearchService.query_result(keyword)