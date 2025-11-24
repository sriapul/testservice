from sqlalchemy import create_engine
from sqlmodel import SQLModel, Session
from .models import Task # registration part

sqlite_url = "sqlite:///task.db"
engine = create_engine(sqlite_url, echo=True)

def init_db():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session
