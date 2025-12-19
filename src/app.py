from fastapi import FastAPI,UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.params import Depends
from fastapi.security import HTTPBearer
from starlette.staticfiles import StaticFiles

from src.routes.private import userPrivateRouter
from .middlewares.jwtAuthentication import jwt_auth
from .routes.common import commonRouter
from .routes.route import MlRouter
from .config.db import Base,engine
from .routes.userRoute import userRouter
security = HTTPBearer()
import os
app = FastAPI()
@app.on_event("startup")
def startup_event():
    print("📌 Creating SQLite tables...")
    Base.metadata.create_all(bind=engine)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOADS_DIR = os.path.join(BASE_DIR, "uploads")

app.mount("/uploads", StaticFiles(directory=UPLOADS_DIR), name="uploads")
# CORS
# app.["UPLOAD_FOLDER"] = "uploads"

# 👇 THIS LINE IS THE KEY

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Include routers
app.include_router(commonRouter,prefix="/api",tags = ["File-Upload"])
app.include_router(MlRouter, prefix="/api/ml", tags=["ML-API"])
app.include_router(userRouter, prefix="/api/user", tags=["User-API"])
app.include_router(userPrivateRouter, prefix="/api/user/private", tags=["User-Private-API"], dependencies=[Depends(security), Depends(jwt_auth)])
