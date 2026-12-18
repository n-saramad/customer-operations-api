from fastapi import APIRouter, HTTPException
from app.schemas import Question
from app.services.ai import ask_ai

router = APIRouter(tags=["AI"])

@router.post('/ask')
def ask(question: Question):
    try:
        return {'answer': ask_ai(question.text)}
    except Exception:
        raise HTTPException(502, 'AI service unavailable')
