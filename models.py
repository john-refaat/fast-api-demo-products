from typing import Optional

from pydantic import BaseModel, Field


class Product(BaseModel):
    id: int
    name: str
    description: Optional[str]
    price: float
    quantity: int

class ProductRequest(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    description: str = Field(default=None, max_length=250)
    price: float = Field(gt=0)
    quantity: int = Field(default=0, ge=0)