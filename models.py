
from database import Base
from sqlalchemy import Column, Integer, String
class User(Base):
  __tablename__ = "users"

  id = Column(Integer, primary_key=True, index=True, autoincrement=True)
  first_name = Column(String(50), nullable=False)
  last_name = Column(String(50), nullable=False)
  number = Column(String(20), nullable=False)
  city_name = Column(String(50), nullable=False)