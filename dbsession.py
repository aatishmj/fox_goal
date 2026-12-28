from sqlalchemy.engine import create_engine
from sqlalchemy.orm import sessionmaker

url = "postgresql://postgres:jawalkar1234@localhost:5432/goal_fox"
engine = create_engine(url)
session = sessionmaker(bind=engine , autoflush=False , autocommit = False)
