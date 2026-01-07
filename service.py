from fastapi import HTTPException
from sqlalchemy.orm import Session

from db_entities import ProductDB
from models import Product, ProductRequest
from sql_alchemy_repository import SqlAlchemyProductRepository

products = [
    ProductRequest(name="Product A", description="Description for Product A", price=19.99, quantity=10),
    ProductRequest(name="Product B", description="Description for Product B", price=29.99, quantity=5),
    ProductRequest(name="Product C", description="Description for Product C", price=39.99, quantity=2),
    ProductRequest(name="Product D", description="Description for Product D", price=49.99, quantity=1)
]


class ProductService:

    def __init__(self, repository):
        print("Initializing ProductService...")
        self.repository = repository

    def init_db(self):
        count =self.repository.count()
        print(f"Products table contains {count} records.")
        if count == 0:
            self.repository.add_all([ProductDB(**p.model_dump(exclude_unset=True)) for p in products])
            print(f"Added {len(products)} records to the Products table.")

    def get_all_products(self):
        return self.repository.list_all()

    def get_product_by_id(self, product_id: int):
        found_product = self.repository.get_by_id(product_id)
        print(found_product)
        if not found_product:
            print(f"Product with ID {product_id} not found")
            raise HTTPException(status_code=404, detail=f"Product with ID {product_id} not found")
        return Product(id=found_product.id,
                       name=found_product.name,
                       description=found_product.description,
                       price=found_product.price,
                       quantity=found_product.quantity)

    def create_product(self, product: ProductRequest):
        created_product = self.repository.add(ProductDB(**product.model_dump(exclude_unset=True)))
        return Product(
            id=created_product.id,
            name=created_product.name,
            description=created_product.description,
            price=created_product.price,
            quantity=created_product.quantity
        )

    def update_product(self, product_id: int, product: ProductRequest):
        found_product = self.repository.get_by_id(product_id)
        print(f"Found product: {found_product}")
        if not found_product:
            raise HTTPException(status_code=404, detail=f"Product with ID {product_id} not found")
        found_product.name = product.name
        found_product.description = product.description
        found_product.price = product.price
        found_product.quantity = product.quantity
        # db.add(updated_product)
        updated_product = self.repository.update(product_id, found_product)
        print(f"Updated product: {updated_product}")
        return Product(
            id=updated_product.id,
            name=updated_product.name,
            description=updated_product.description,
            price=updated_product.price,
            quantity=updated_product.quantity
        )

    def delete_product(self, product_id: int):
        found_product = self.repository.get_by_id(product_id)
        print(f"Found product: {found_product}")
        if not found_product:
            raise HTTPException(status_code=404, detail=f"Product with ID {product_id} not found")
        self.repository.delete(product_id)
        print(f"Deleted product: {found_product}")
        return {"message": f"Product with ID {product_id} deleted"}

