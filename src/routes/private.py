from fastapi import APIRouter, Depends
from src.middlewares.jwtAuthentication import jwt_auth
from ..Views.userView import get_user, changePassword

userPrivateRouter: APIRouter = APIRouter()

userPrivateRouter.get('/getUser')(get_user)
userPrivateRouter.put("/changePassword")(changePassword)