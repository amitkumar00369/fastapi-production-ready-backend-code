from fastapi import APIRouter

from src.Views.commonView import uploadImage

commonRouter = APIRouter()
commonRouter.post("/fileUpload")(uploadImage)