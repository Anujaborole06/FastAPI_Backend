import models
import schemas
from sqlalchemy.orm import Session

def create_user(dbs:Session,users:schemas.Usercreate):
    db_user = models.User(
        first_name=users.first_name,
        last_name=users.last_name,
        number=users.number,
        city_name=users.city_name
    )
    dbs.add(db_user)
    dbs.commit()
    dbs.refresh(db_user)
    return db_user

def get_users(db:Session):
    return db.query(models.User).all()

from sqlalchemy.orm import Session
import models
import schemas

def update_user(dbs: Session, user_id: int, user_data: schemas.UserUpdate):
    db_user = dbs.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        return None



    update_fields = user_data.model_dump(exclude_unset=True)
    print(object)
    for key, value in update_fields.items():
        setattr(db_user, key, value)

    dbs.commit()
    dbs.refresh(db_user)
    return db_user