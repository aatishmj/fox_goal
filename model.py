from pydantic import BaseModel 
from datetime import datetime


class Suser(BaseModel) :
    id : int
    name : str
    email : str
    age : int
    weight : float
    height : float


    
class Stask(BaseModel) :
    id : int
    name :str
    desc : str
    start_time : datetime
    end_time : datetime
