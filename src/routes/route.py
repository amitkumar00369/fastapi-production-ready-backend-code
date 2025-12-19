from fastapi import APIRouter
from ..Views.mlView import create_data,getAll,prediction

MlRouter: APIRouter = APIRouter()

MlRouter.post("/create")(create_data)
MlRouter.get("/getAll")(getAll)
MlRouter.post("/predict")(prediction)
