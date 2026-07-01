

import os
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles

from inference import identify_plant  

app = FastAPI(title="Nepal Medicinal Plant Intelligence API")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/identify")
async def identify(image: UploadFile = File(...)):
    image_bytes = await image.read()
    if not image_bytes:
        return JSONResponse(
            {"success": False, "reason": "not_a_plant", "message": "No image received."}
        )
   
    return identify_plant(image_bytes)



if os.path.isdir("static"):
    app.mount("/", StaticFiles(directory="static", html=True), name="static")
