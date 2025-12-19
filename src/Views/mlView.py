from fastapi import FastAPI, Response, Request
from starlette import status

from ..validations.mlvalidation import mlRequiredFields, requiredPredictFields
from ..services.mlservice import MlService
from ..services.linearRegressionService import ModelService
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder


# app = FastAPI()
# @app.post("/createData")
async def create_data(data: mlRequiredFields):
    resData = await run_in_threadpool(MlService.createMlModel, data.dict())
    return JSONResponse(status_code=status.HTTP_201_CREATED, content=resData)

async def getAll():
    resData = await run_in_threadpool(MlService.getMlModel)
    return JSONResponse(status_code=status.HTTP_200_OK, content=resData)

async def prediction(data: requiredPredictFields):
    payload = data.dict()
    resData = await run_in_threadpool(MlService.getMlModel)

    models = await run_in_threadpool(ModelService.createModel, resData)
    predictData = await run_in_threadpool(ModelService.predictModel, payload)
    responseData = {
        "prediction": predictData,
        "year": payload["year"],
        "type": payload["type"],
        "modelAccuracy": models["score"],
    }
    return JSONResponse(status_code=status.HTTP_200_OK, content=responseData)

