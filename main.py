from fastapi import FastAPI , Depends
from database_model import Base
from dbsession import engine
from dbsession import session
from sqlalchemy.orm import Session
from model import Suser , Stask
from database_model import User , task


app = FastAPI()



Base.metadata.create_all(bind = engine)


def get_db() :
    db = session()
    try :
        yield db
    finally :
        db.close()


@app.get("/")
def home():
    return {"Hello this is working"}


@app.post("/add_user")
def add_user(user :Suser , db : Session = Depends(get_db)) :
    db.add(User(**user.model_dump()))
    db.commit()
    return user
    
@app.get("/all_users")
def get_all_users(db : Session = Depends(get_db)) :
    data = db.query(User).all()
    return data


@app.post("/add_task") 
async def user_task(t : Stask , db : Session = Depends(get_db)):
    data = db.add(task(**t.model_dump()))
    db.commit()
    return t


@app.get("/all_tasks")
def get_all_users(db : Session = Depends(get_db)) :
    data = db.query(task).all()
    return data
