from fastapi import APIRouter, Depends
from shared import response
from modules.home.service import Home

router = APIRouter(prefix="/home")

@router.get("/featured")
def get_featured():
    return response.success(Home.get_featured())

@router.get("/latest")
def get_latest():
    return response.success(Home.get_latest())