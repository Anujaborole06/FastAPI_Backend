from pydantic import BaseModel
class Usercreate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    number: str | None = None
    city_name: str | None = None
class UserResponse(Usercreate):
    id:int
    class Config:
      from_attributes = True
