from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends
from starlette.middleware.cors import CORSMiddleware

from dependencies import get_products_service, init_db
from models import Product, ProductRequest
from service import ProductService


@asynccontextmanager
async def lifespan(fa: FastAPI):
    await init_db()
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
def read_products(service: ProductService = Depends(get_products_service)):
    return service.get_all_products()


@app.get("/products/{product_id}", response_model=Product)
def read_product(product_id: int, service: ProductService = Depends(get_products_service)):
    return service.get_product_by_id(product_id)


@app.post("/products", response_model=Product)
def create_product(product_request: ProductRequest, service: ProductService = Depends(get_products_service)):
    return service.create_product(product_request)


@app.put("/products/{product_id}", response_model=Product)
def update_product(product_id: int, product_request: ProductRequest,
                   service: ProductService = Depends(get_products_service)):
    return service.update_product(product_id, product_request)


@app.delete("/products/{product_id}")
def delete_product(product_id: int, service: ProductService = Depends(get_products_service)):
    return service.delete_product(product_id)
