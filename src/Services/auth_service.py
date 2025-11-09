from fastapi import HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from Models.user_models import User
from Schemas.auth_schemas import UserRegister
from sqlalchemy.orm import Session
from helpers.jwt import generate_token

from helpers.bcrypt import hash_password, verify_password

async def Register_user_service(db: Session, data: UserRegister):
    try:

        user = db.query(User).filter(User.email == data.email).first()
        if user:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='El correo electronico ya esta registrado')
        
        password_hash = hash_password(data.password)
        new_user = User(
            name=data.name,
            email=data.email,
            password=password_hash
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return 'Usuario registrado con exito'
    
    except HTTPException as e:
        raise e

    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f'algo salio mal ERROR: {str(e)}')    
    

async def Login_user_service(db: Session, form_data: OAuth2PasswordRequestForm):
    try:

        user = db.query(User).filter(User.email == form_data.username).first()
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='No estas autenticado, email incorrecto')
        
        if not user.is_active:
            raise HTTPException(status.HTTP_403_FORBIDDEN, detail='Usuario inactivo')
        
        password_compare = verify_password(form_data.password, user.password)
        if not password_compare:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='No estas autenticado, password incorrecto')
        
        token = generate_token(data={'sub': user.email})
        return token

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f'algo salio mal ERROR: {str(e)}')    