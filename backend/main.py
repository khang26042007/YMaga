from fastapi import FastAPI
import uvicorn
from core.exceptions import *
from modules.home.controller import router as home_router
from modules.posts.controller import router as post_router

app = FastAPI()
app.add_exception_handler(NotFoundError, not_found_handler)
app.add_exception_handler(AuthError, unauthorized_handler)
app.add_exception_handler(InvalidCommentError, invalid_cmt_handler)
app.include_router(home_router)
app.include_router(post_router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=5000, reload=True)