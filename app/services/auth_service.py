from sqlalchemy.orm import Session
from app.models.user import User

def get_user_by_email(db:session, email:str ):
    return db.qurey(User).filter(User.email==email).first()