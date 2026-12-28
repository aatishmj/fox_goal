from sqlalchemy import Column , Integer , Float , String , DateTime
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class User(Base):

    __tablename__ = "User"

    id = Column(Integer , primary_key=True , index=True)
    name = Column(String)
    email = Column(String)
    age = Column(Integer)
    weight = Column(Float)
    height = Column(Float)
    
    
class task(Base) :
    __tablename__ = "task"
    id = Column(Integer , primary_key=True , index=True)
    name = Column(String)
    desc = Column(String)
    start_time = Column(DateTime)
    end_time = Column(DateTime)
