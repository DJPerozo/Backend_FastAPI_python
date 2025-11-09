from fastapi import HTTPException, status, Depends
from Schemas.auth_schemas import TokenData
from sqlalchemy.orm import Session
from Config.db import SECRET_JWT, get_db
from Models.user_models import User

from fastapi.security import OAuth2PasswordBearer

oauth2 = OAuth2PasswordBearer(tokenUrl='token')
import jwt

def verify_jwt(token: str):
    try:

        decoded =   jwt.decode(token, SECRET_JWT, algorithms=['HS256']) 
        email: str = decoded.get('sub')

        if email is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='No estas autenticado')
        
        return TokenData(email=email)
    
    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f'algo salio mal ERROR: {str(e)}')    


def get_current_user(token: str = Depends(oauth2), db: Session = Depends(get_db)):
    try:

        token_data = verify_jwt(token)

        user = db.query(User).filter(User.email == token_data.email).first()
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='No estas autenticado')
        
        if not user.is_active:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail='Usuario inactivo')
        
        return user

    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f'algo salio mal ERROR: {str(e)}')   

