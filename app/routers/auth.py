from app.database import getdb
from fastapi import APIRouter, Depends
from app.schemas.auth import UserRegister, UserLogin
from sqlalchemy.orm import Session


router = APIRouter(
    prefix="/auth",
    tags=["auth"]
)
@router.post("/register")
def register(user: UserRegister,
             db:Session = Depends(getdb)):
    return {"email": user.email, "password": user.password, "name": user.name, "message": "User registered successfully."}

@router.post("/login")
def login(user: UserLogin,
          db:Session = Depends(getdb)):
    return {"email": user.email, "password": user.password, "message": "Login endpoint is created successfully."}


