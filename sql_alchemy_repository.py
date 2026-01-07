from typing import Optional, List

from sqlalchemy.orm import Session

from database import engine
from db_entities import ProductDB, Base
from repository import ProductRepository

Base.metadata.create_all(bind=engine)


class SqlAlchemyProductRepository(ProductRepository):

    def __init__(self, db: Session):
        self.db = db

    def count(self) -> int:
        return self.db.query(ProductDB).count()

    def get_by_id(self, product_id: int) -> Optional[ProductDB]:
        return  self.db.query(ProductDB).filter(ProductDB.id == product_id).first()

    def add(self, product: ProductDB) -> ProductDB:
        self.db.add(product)
        self.db.commit()
        self.db.refresh(product)
        return product

    def add_all(self, products: List[ProductDB]) -> None:
        self.db.add_all(products)
        self.db.commit()

    def list_all(self):
        return self.db.query(ProductDB).all()

    def update(self, product_id: int, product: ProductDB) -> Optional[ProductDB]:
        #self.db.query(ProductDB).filter(ProductDB.id == product_id).update(product)
        self.db.commit()
        self.db.refresh(product)
        return product

    def delete(self, product_id: int) -> None:
        product = self.db.query(ProductDB).filter(ProductDB.id == product_id).first()
        if product:
            self.db.delete(product)
            self.db.commit()