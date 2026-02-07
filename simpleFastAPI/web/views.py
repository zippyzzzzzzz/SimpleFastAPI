import requests
from django.shortcuts import render

FASTAPI_URL = "http://127.0.0.1:8001"

def index(request):
    result = None

    if request.method == "POST":
        image = request.FILES["image"]

        try:
            response = requests.post(
                f"{FASTAPI_URL}/analyze",
                files={"file": image}
            )
            result = response.json()

            # แก้ path image ให้ชี้ไป FastAPI
            if "image_url" in result:
                result["image_url"] = FASTAPI_URL + result["image_url"]

        except:
            result = {"error": "FastAPI not running"}

    return render(request, "index.html", {"result": result})
