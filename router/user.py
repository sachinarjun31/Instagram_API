from fastapi import APIRouter,Depends
from router.schemas import UserBase,UserDisplay
from sqlalchemy.orm import Session
from db.database import get_db
from db import db_user

router=APIRouter(
    prefix='/user',
    tags=['user']
)

@router.post('/',response_model=UserDisplay)
def create_user( request:UserBase,db : Session=Depends(get_db)):
    return db_user.create_user(db,request)


@router.get('/user',response_model=UserDisplay)
def get_current_user(username:str,db:Session=Depends(get_db)):
    return db_user.get_current_user(db,username)