from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from Config.db import get_db
from Models.user_models import User
from Schemas.auth_schemas import UserRegister, UserResponde

from Services.auth_service import Register_user_service, Login_user_service
from middleware.verify_jwt import get_current_user

auth_router = APIRouter(prefix='/api/auth')


@auth_router.post('/register', response_model=str, status_code=status.HTTP_201_CREATED)
async def register(data: UserRegister, db: Session = Depends(get_db)):
    return await Register_user_service(db, data)


@auth_router.post('/login', response_model=str, status_code=status.HTTP_200_OK)
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    return await Login_user_service(db, form_data)


@auth_router.get('/profile', response_model=UserResponde, status_code=status.HTTP_200_OK)
async def profile(current_user: User = Depends(get_current_user)):
    return current_user