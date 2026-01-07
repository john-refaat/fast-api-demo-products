from fastapi import Depends
from sqlalchemy.orm import Session

from database import session_maker
from repository import ProductRepository
from service import ProductService
from sql_alchemy_repository import SqlAlchemyProductRepository


async def get_db():
    db = session_maker()
    try:
        yield db
    finally:
        db.close()

async def get_sqlalchemy_repository(db: Session = Depends(get_db)):
    return SqlAlchemyProductRepository(db)

async def get_products_service(repo: ProductRepository = Depends(get_sqlalchemy_repository)):
    return ProductService(repo)


async def init_db():
    print("Starting FastAPI application...")
    print("Initializing database...")
    async for db in get_db():
        try:
            repo = await get_sqlalchemy_repository(db)
            product_service = await get_products_service(repo)
            product_service.load_data()
        finally:
            db.close()