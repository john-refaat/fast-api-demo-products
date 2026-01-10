from typing import Optional

from pydantic import BaseModel, Field


class Product(BaseModel):
    id: int
    name: str
    description: Optional[str]
    price: float
    quantity: int

    def __str__(self):
        return (f"Product(id={self.id}, name={self.name}, description={self.description}, "
                f"price={self.price}, quantity={self.quantity})")

class ProductRequest(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    description: str = Field(default=None, max_length=250)
    price: float = Field(gt=0)
    quantity: int = Field(default=0, ge=0)


class User(BaseModel):
    id: int
    username: str
    hashed_password: str

class LoginRequest(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str