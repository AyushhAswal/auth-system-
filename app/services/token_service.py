
from datetime import datetime, timedelta, timezone

from jose import jwt

from app.core.config import settings



def create_access_token(data : dict ) -> str:
    to_encode = data.copy()
    
    expire = datetime.now(timezone.utc)+ timedelta(minutes= settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire,
                      "type": "access"})
    encoded_jwt= jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt


def create_refresh_access_token(data:dict)->str:
    to_encode= data.copy()
    expire= datetime.now(timezone.utc)+ timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
    to_encode.update({"exp": expire,"type": "refresh"})
    encoded_jwt= jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt