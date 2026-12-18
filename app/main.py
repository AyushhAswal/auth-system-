from fastapi import FastAPI
from app.routers.auth import router as auth_router 
from app.database import engine, Base
from app.models import User
app = FastAPI(
    title="Basic Authentication API"
)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Basic Authentication API!"}


app.include_router(auth_router)
Base.metadata.create_all(bind=engine)