from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends
from starlette.middleware.cors import CORSMiddleware

from models import Product, ProductRequest
from repository import ProductRepository
from service import ProductService
from sql_alchemy_repository import get_sqlalchemy_repository, get_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting FastAPI application...")
    print("Initializing database...")
    async for db in get_db():
        try:
            repo = await get_sqlalchemy_repository(db)
            product_service = ProductService(repo)
            product_service.init_db()
        finally:
            db.close()

    yield
    print("Stopping FastAPI application...")


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=['http://localhost:3000'],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
    allow_headers=['*'],
)


@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI Application"}


@app.get("/products")
def read_products(repo: ProductRepository = Depends(get_sqlalchemy_repository)):
    product_service = ProductService(repo)
    return product_service.get_all_products()


@app.get("/products/{product_id}", response_model=Product)
def read_product(product_id: int, repo: ProductRepository = Depends(get_sqlalchemy_repository)):
    product_service = ProductService(repo)
    return product_service.get_product_by_id(product_id)


@app.post("/products", response_model=Product)
def create_product(product_request: ProductRequest, repo: ProductRepository = Depends(get_sqlalchemy_repository)):
    product_service = ProductService(repo)
    return product_service.create_product(product_request)


@app.put("/products/{product_id}", response_model=Product)
def update_product(product_id: int, product_request: ProductRequest,
                   repo: ProductRepository = Depends(get_sqlalchemy_repository)):
    product_service = ProductService(repo)
    return product_service.update_product(product_id, product_request)


@app.delete("/products/{product_id}")
def delete_product(product_id: int, repo: ProductRepository = Depends(get_sqlalchemy_repository)):
    product_service = ProductService(repo)
    return product_service.delete_product(product_id)
