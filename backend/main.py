from fastapi import FastAPI
import uvicorn
from core.exceptions import *
from modules.home.controller import router as home_router
from modules.posts.controller import router as post_router
from modules.topics.controller import router as topic_router
from modules.user.controller import router as user_router
from modules.upload.controller import router as upload_router
from modules.dashboard.controller import router as admin_router

app = FastAPI()
app.add_exception_handler(NotFoundError, not_found_handler)
app.add_exception_handler(AuthError, unauthorized_handler)
app.add_exception_handler(UserVerifyError, user_verify_handler)
app.add_exception_handler(InvalidContentError, invalid_content_handler)
app.add_exception_handler(ForbiddenError, forbidden_handler)
app.add_exception_handler(ConflictError, conflict_handler)
app.add_exception_handler(FileNotSupportError, file_error_handler)
app.add_exception_handler(PendingModerationError, pending_handler)
app.include_router(home_router)
app.include_router(post_router)
app.include_router(topic_router)
app.include_router(user_router)
app.include_router(upload_router)
app.include_router(admin_router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=5000, reload=True)