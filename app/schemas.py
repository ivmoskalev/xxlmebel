from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, EmailStr


class FurnitureOut(BaseModel):
    id: int
    name: str
    price: Decimal
    category: str

    class Config:
        from_attributes = True


class OrderCreate(BaseModel):
    email: EmailStr
    furniture_ids: list[int]


class OrderItemOut(BaseModel):
    furniture: FurnitureOut

    class Config:
        from_attributes = True


class OrderOut(BaseModel):
    id: int
    email: str
    total: Decimal
    created_at: datetime
    items: list[OrderItemOut]

    class Config:
        from_attributes = True
