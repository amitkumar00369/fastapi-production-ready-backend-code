import os
import uuid
from fastapi import File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
load_dotenv()

from src.services.commonService import CommonService
from src.validations.fileValidation import fileValidation

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPLOADS_DIR = os.path.join(BASE_DIR, "uploads","images")

async def uploadImage(file: UploadFile = File(...)):
    filename = await CommonService.saveImage(file)
    localUrl = os.getenv("localUrl")
    file_url = f"{localUrl}/{filename}"

    return JSONResponse(
        status_code=200,
        content={
            "message": "Image uploaded successfully",
            "url": file_url
        }
    )
