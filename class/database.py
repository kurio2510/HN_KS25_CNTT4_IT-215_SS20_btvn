from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DB_URL = "mysql+pymysql://root:booiscareyou@localhost:3306/studentdb"

engine = create_engine(DB_URL)

LocaSession = sessionmaker(
    autoflush=False,
    bind=engine,
    autocommit=False
)

Base = declarative_base()

def get_db():
    db = LocaSession()
    try:
        yield db
    finally:
        db.close()