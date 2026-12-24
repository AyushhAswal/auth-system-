from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from jose import jwt, JWTError

from app.core.config import settings
from app.database import getdb
from app.models.user import User
#tokenUrl="/auth/login" this is the endpoint where the user will send their username and password to get a token. The token will be used to authenticate the user in subsequent requests.
def get_current_user(db:Session = Depends(getdb),token : str = Depends(OAuth2PasswordBearer(tokenUrl="/auth/login"))):
    credentials_exception = HTTPException(
        status_code=401,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    
    )
    print(f"Received token: {token}")  # Debugging line
    print("STEP 1: Function entered")
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        print("STEP 2: JWT decoded successfully")
        print("Payload:", payload)
        user_id: str = payload.get("sub")
        print("User ID:", user_id)
        print("Token type:", payload.get("type"))
        print(f"Decoded payload: {payload}")  # Debugging line
        if user_id is None or payload.get("type") != "access":
            raise credentials_exception
    except JWTError:
        
        raise credentials_exception
    user = db.query(User).filter(User.id == int(user_id)).first()
    print("STEP 4: Database user:", user)
    if user is None:
        raise credentials_exception
    return user