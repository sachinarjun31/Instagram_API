from .database import Base
from sqlalchemy.orm.session import Session
from router.schemas import UserBase
from db.models import DbUser
from db.hashing import Hash
from fastapi import HTTPException,status

def create_user(db : Session , request : UserBase):
    new_user=DbUser(
        username=request.Username,
        email=request.email,
        password=Hash.bcrypt(request.password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def get_current_user(db:Session,username:str):
    user=db.query(DbUser).filter(DbUser.username==username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f'user with username {username} not found')
    return user

    