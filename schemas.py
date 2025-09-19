# schemas.py
from pydantic import BaseModel
from typing import List, Optional

# ---------- Product Schemas ----------
class ProductBase(BaseModel):
    name: str
    price: float

class ProductCreate(ProductBase):
    pass  # Used when creating a product

class Product(ProductBase):
    id: int

    class Config:
        orm_mode = True  # Tells Pydantic to work with SQLAlchemy models


# ---------- Order Schemas ----------
class OrderBase(BaseModel):
    product_id: int
    quantity: int

class OrderCreate(OrderBase):
    pass  # Used when creating an order

class Order(OrderBase):
    id: int
    product: Optional[Product] = None  # Nested product info if needed

    class Config:
        orm_mode = True
