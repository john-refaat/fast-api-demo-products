from fastapi import Depends
from sqlalchemy.orm import Session

from database import session_maker
from repository import ProductRepository
from service import ProductService
from sql_alchemy_repository import SqlAlchemyProductRepository, SqlAlchemyUserRepository


async def get_db():
    db = session_maker()
    try:
        yield db
    finally:
        db.close()

async def get_product_repository(db: Session = Depends(get_db)):
    return SqlAlchemyProductRepository(db)

async def get_user_repository(db: Session = Depends(get_db)):
    return SqlAlchemyUserRepository(db)

async def get_products_service(repo: ProductRepository = Depends(get_product_repository)):
    return ProductService(repo)




