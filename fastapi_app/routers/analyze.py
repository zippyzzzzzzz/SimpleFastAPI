from fastapi import APIRouter, UploadFile, File
from services.vision_services import detect
from services.llm_services import generate_report

router = APIRouter()

@router.post("/analyze")
async def analyze(file: UploadFile = File(...)):

    temp_path = "temp/temp.jpg"

    with open(temp_path, "wb") as buffer:
        buffer.write(await file.read())

    vision_result = detect(temp_path)

    results = vision_result["results"]
    image_url = vision_result["image_url"]

    report = generate_report(results)

    return {
        "results": results,
        "image_url": image_url,
        "report": report
    }
