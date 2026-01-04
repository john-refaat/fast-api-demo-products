import threading

from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from starlette.middleware.cors import CORSMiddleware

from database import engine, session_maker
from models import Product, ProductRequest
import db_entities

db_entities.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=['http://localhost:3000'],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
    allow_headers=['*'],
)

products = [
    ProductRequest(name="Product A", description="Description for Product A", price=19.99, quantity=10),
    ProductRequest(name="Product B", description="Description for Product B", price=29.99, quantity=5),
    ProductRequest(name="Product C", description="Description for Product C", price=39.99, quantity=2),
    ProductRequest(name="Product D", description="Description for Product D", price=49.99, quantity=1)
]

def init_db():
    with session_maker() as db:
        count = db.query(db_entities.Product).count()
        print(f"Products table contains {count} records.")
        if count == 0:
            for product in products:
                db.add(db_entities.Product(**product.model_dump(exclude_unset=True)))
                count += 1
            db.commit()
            print(f"Added {count} records to the Products table.")



init_db()

def get_db():
    db = session_maker()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI Application"}


@app.get("/products")
def read_products(db: Session = Depends(get_db)):
    return db.query(db_entities.Product).all()

@app.get("/products/{product_id}", response_model=Product)
def read_product(product_id: int, db: Session = Depends(get_db)):
    found_product =  db.query(db_entities.Product).filter(db_entities.Product.id == product_id).first()
    print(found_product)
    if not found_product:
        print(f"Product with ID {product_id} not found")
        raise HTTPException(status_code=404, detail=f"Product with ID {product_id} not found")
    return Product(id=found_product.id,
                   name=found_product.name,
                   description=found_product.description,
                   price=found_product.price,
                   quantity=found_product.quantity)

@app.post("/products", response_model=Product)
def create_product(product_request: ProductRequest, db: Session = Depends(get_db)):
    db.add(db_entities.Product(**product_request.model_dump(exclude_unset=True)))
    db.commit()
    created_product = db.query(db_entities.Product).filter(db_entities.Product.name == product_request.name).first()
    return Product(
        id=created_product.id,
        name=created_product.name,
        description=created_product.description,
        price=created_product.price,
        quantity=created_product.quantity
    )

@app.put("/products/{product_id}", response_model=Product)
def update_product(product_id: int, product_request: ProductRequest, db: Session = Depends(get_db)):
    updated_product = db.query(db_entities.Product).filter(db_entities.Product.id == product_id).first()
    print(f"Found product: {updated_product}")
    if not updated_product:
        raise HTTPException(status_code=404, detail=f"Product with ID {product_id} not found")
    updated_product.name = product_request.name
    updated_product.description = product_request.description
    updated_product.price = product_request.price
    updated_product.quantity = product_request.quantity
    # db.add(updated_product)
    db.commit()
    print(f"Updated product: {updated_product}")
    return Product(
        id=updated_product.id,
        name=updated_product.name,
        description=updated_product.description,
        price=updated_product.price,
        quantity=updated_product.quantity
    )

@app.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    found_product = db.query(db_entities.Product).filter(db_entities.Product.id == product_id).first()
    print(f"Found product: {found_product}")
    if not found_product:
        raise HTTPException(status_code=404, detail=f"Product with ID {product_id} not found")
    db.delete(found_product)
    db.commit()
    print(f"Deleted product: {found_product}")
    return {"message": f"Product with ID {product_id} deleted"}
