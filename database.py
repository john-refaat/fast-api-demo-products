from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from models import Product

db_url = "postgresql://postgres:postgres@localhost:5432/telusko"
engine = create_engine(db_url)
session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)


if __name__ == '__main__':
    print(session_maker)
    print(type(session_maker))
    session = session_maker()
    print(session)
    print(type(session))
    print("connection established!")
    session.close()