from fastapi import APIRouter
from pydantic import BaseModel
from services.llm_services import generate_report

router = APIRouter()

class LLMInput(BaseModel):
    label: str
    confidence: float

@router.post("/genai")
async def genai(data: LLMInput):

    report = generate_report(data.label, data.confidence)

    return {"report": report}
