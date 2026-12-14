from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy.orm import Session
import crud
import models
import schemas
from database import engine, get_db

models.Base.metadata.create_all(bind=engine)
anuja = FastAPI()


@anuja.post("/users/", response_model=schemas.UserResponse)
def create_user(users: schemas.Usercreate, dbs: Session = Depends(get_db)):
    return crud.create_user(dbs=dbs, users=users)


@anuja.get("/response/", response_model=list[schemas.UserResponse])
def read_user(dbs: Session = Depends(get_db)):
    return crud.get_users(dbs)


@anuja.patch("/users/{user_id}", response_model=schemas.UserResponse)
def update_user(
    user_id: int,
    user_data: schemas.Usercreate,
    dbs: Session = Depends(get_db),
):
    updated_user = crud.update_user(dbs=dbs, user_id=user_id, user_data=user_data)
    if not updated_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found",
        )
    return updated_user

