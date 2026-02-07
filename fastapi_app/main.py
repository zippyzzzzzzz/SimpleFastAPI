from fastapi import FastAPI

from routers.vision import router as vision_router
from routers.llm import router as llm_router
from routers.analyze import router as analyze_router

from fastapi.staticfiles import StaticFiles


app = FastAPI(title="PCB Defect AI Service")

app.mount("/media", StaticFiles(directory="media"), name="media")

app.include_router(vision_router)
app.include_router(llm_router)
app.include_router(analyze_router)
