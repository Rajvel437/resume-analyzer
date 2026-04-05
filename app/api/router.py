from fastapi import APIRouter
from app.api.routes.resume_upload import router as resume_upload_router
from app.api.routes.chat import router as chat_router

router = APIRouter()

router.include_router(resume_upload_router,prefix="/v1",tags=["Resume Analyser"])
router.include_router(chat_router,prefix="/v1",tags=["Resume Analyser"])


