from fastapi import APIRouter
from ..Views.userView import create_user,userLogin

userRouter: APIRouter = APIRouter()


userRouter.post("/create")(create_user)
userRouter.post("/login")(userLogin)

