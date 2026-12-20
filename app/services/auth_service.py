from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.auth import UserLogin, UserRegister
from pwdlib import PasswordHash 
def get_user_by_email(db:Session, email:str ):
    return db.query(User).filter(User.email==email).first()

password_hasher = PasswordHash.recommended()

def register_user(db:Session , user : UserRegister ):
    existing_user= get_user_by_email(db,user.email)
    if existing_user:
        raise ValueError("User with this email already exists.")
    hashed_password = password_hasher.hash(user.password)
    print(f"Hashed password: {hashed_password}")  # Debugging line
    
    new_user= User(email=user.email, password=hashed_password, name=user.name)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
 


def login_user(db:Session, user: UserLogin):
    existing_user= get_user_by_email(db,user.email)
    if not existing_user:
        raise ValueError("User with this email does not exist.")
    ispassword_correct= password_hasher.verify(user.password, existing_user.password)
    if not ispassword_correct:
        raise ValueError("Incorrect password.")
    return existing_user
      