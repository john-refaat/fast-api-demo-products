from typing import Optional, List

from sqlalchemy.orm import Session

from database import engine
from db_entities import ProductDB, Base, UserDB
from repository import ProductRepository, UserRepository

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


class SqlAlchemyUserRepository(UserRepository):

    def add(self, username: str, hashed_password: str) -> Optional[UserDB]:
        user = UserDB(username=username, hashed_password=hashed_password)
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    def count(self) -> int:
        return self.db.query(UserDB).count()

    def __init__(self, db: Session):
        self.db = db

    def find_by_username(self, username: str) -> Optional[dict]:
        return self.db.query(UserDB).filter(UserDB.username == username).first()
