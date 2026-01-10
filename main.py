from contextlib import asynccontextmanager
from datetime import timedelta

from fastapi import FastAPI, Depends, HTTPException, status
from starlette.middleware.cors import CORSMiddleware

from dependencies import get_products_service, get_db
from initialization import init_db
from models import Product, ProductRequest, Token, LoginRequest, User
from service import ProductService
from auth import (
    get_auth_service,
    create_access_token,
    get_current_user,
    ACCESS_TOKEN_EXPIRE_MINUTES, AuthService
)


@asynccontextmanager
async def lifespan(fa: FastAPI):
    print("Starting FastAPI application...")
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


# NEW: Login endpoint (public - no authentication required)
@app.post("/login", response_model=Token)
def login(login_request: LoginRequest, service: AuthService = Depends(get_auth_service)):
    user = service.authenticate_user(login_request.username, login_request.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}


@app.get("/products")
def read_products(service: ProductService = Depends(get_products_service),
                  current_user: User = Depends(get_current_user)):  # Requires authentication
    print(f"Current user: {current_user.username}")
    return service.get_all_products()


@app.get("/products/{product_id}", response_model=Product)
def read_product(product_id: int, service: ProductService = Depends(get_products_service),
                 current_user: User = Depends(get_current_user)):  # Requires authentication
    print(f"Current user: {current_user.username}")
    return service.get_product_by_id(product_id)


@app.post("/products", response_model=Product)
def create_product(product_request: ProductRequest,
                   service: ProductService = Depends(get_products_service),
                   current_user: User = Depends(get_current_user)):  # Requires authentication
    print(f"Current user: {current_user.username}")
    return service.create_product(product_request)


@app.put("/products/{product_id}", response_model=Product)
def update_product(product_id: int, product_request: ProductRequest,
                   service: ProductService = Depends(get_products_service),
                   current_user: User = Depends(get_current_user)):  # Requires authentication
    print(f"Current user: {current_user.username}")
    return service.update_product(product_id, product_request)


@app.delete("/products/{product_id}")
def delete_product(product_id: int,
                   service: ProductService = Depends(get_products_service),
                   current_user: User = Depends(get_current_user)):  # Requires authentication
    print(f"Current user: {current_user.username}")
    return service.delete_product(product_id)
