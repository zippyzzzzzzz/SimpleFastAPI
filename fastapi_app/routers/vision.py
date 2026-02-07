from fastapi import APIRouter, UploadFile, File
from services.vision_services import detect
import os

router = APIRouter()

os.makedirs("temp", exist_ok=True)

@router.post("/predict")
async def predict(file: UploadFile = File(...)):

    temp_path = "temp/temp.jpg"

    with open(temp_path, "wb") as buffer:
        buffer.write(await file.read())

    result = detect(temp_path)

    return result
