from fastapi import APIRouter
from modules.home.service import Home

router = APIRouter(prefix="/home")

@router.get("/featured")
def get_featured():
    return Home.get_featured()

@router.get("/latest")
def get_latest():
    return Home.get_latest()

@router.get("/topics")
def get_latest():
    return Home.get_topics()