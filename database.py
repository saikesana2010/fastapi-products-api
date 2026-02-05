
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from sqlalchemy import Column, Integer
db_url = "postgresql://postgres:0317@localhost:5432/telusko"

engine = create_engine(db_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
id = Column(Integer, primary_key=True, index=True, autoincrement=True)