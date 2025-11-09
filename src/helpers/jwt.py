from fastapi import HTTPException, status

from Config.db import SECRET_JWT
from datetime import datetime, timedelta
import jwt

def generate_token(data: dict):
    try:
        
        data_token = data.copy()
        expire = datetime.utcnow() + timedelta(days=1)

        data_token.update({'exp': expire})

        token = jwt.encode(data_token, SECRET_JWT, algorithm="HS256")
        return token
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f'algo salio mal ERROR: {str(e)}')