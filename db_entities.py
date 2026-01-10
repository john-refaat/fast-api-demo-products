from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class ProductDB(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String)
    price = Column(Float)
    description = Column(String, nullable=True)
    quantity = Column(Integer)

    def __repr__(self):
        return f"<Product {self.name}>"

    def __str__(self):
        return f"Product(id={self.id}, name={self.name}, price={self.price}, quantity={self.quantity})"


