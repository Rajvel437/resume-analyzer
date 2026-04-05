from fastapi import APIRouter
from app.models.request_models import ChatRequest
from app.services.rag_service import ask_question

router = APIRouter()

@router.post("/ask")
async def chat_with_resume(request: ChatRequest):

    response = ask_question(request.question)

    return {"answer": response}