from app.core.security import get_current_user
from app.database import getdb
from app.models.user import User
from fastapi import APIRouter, Depends, HTTPException 
from app.schemas.auth import UserRegister, UserLogin
from sqlalchemy.orm import Session
from app.services.token_service import create_access_token, create_refresh_access_token
from app.services.auth_service import register_user, login_user
from app.core.config import settings

from jose import JWTError, jwt


router = APIRouter(
    prefix="/auth",
    tags=["auth"]
)
@router.post("/register")
def register(user: UserRegister,
             db:Session = Depends(getdb)):
    
    try : 
        new_user = register_user(db, user)
        return {"id": new_user.id, "email": new_user.email, "name": new_user.name, "message": "User registered successfully."}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
@router.post("/login")
def login(user: UserLogin,
          db:Session = Depends(getdb)):
    try:
        existing_user= login_user(db, user)
        access_token= create_access_token({"sub": str(existing_user.id)})
        refresh_token= create_refresh_access_token({"sub": str(existing_user.id)})
        return {"access_token": access_token, "refresh_token": refresh_token, "token_type": "bearer", "message": "Login successful."}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))    


@router.post("/refresh")
def refresh_token(refresh_token:str):
    try:
        payload = jwt.decode(refresh_token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        if playload.get("type") != "refresh":
            raise HTTPException(status_code=400, detail="Invalid token type.")
        user_id = payload.get("sub")
        if not user_id:
            raise HTTPException(status_code=400, detail="Invalid token payload.")
        new_access_token = create_access_token({"sub": user_id})
        return {
            "access_token": new_access_token,
            "token_type": "bearer"
        }
        
    except JWTError:
        raise HTTPException(status_code=401, detail="Refresh token has expired.")
    
    
@router.get("/me")
def get_me(user: User = Depends(get_current_user)):
    return {"id": user.id, "email": user.email, "name": user.name}

    