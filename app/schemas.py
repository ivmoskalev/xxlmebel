from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, EmailStr


class FurnitureOut(BaseModel):
    id: int
    name: str
    price: Decimal
    category: str

    model_config = ConfigDict(from_attributes=True)


class OrderCreate(BaseModel):
    email: EmailStr
    furniture_ids: list[int]


class OrderItemOut(BaseModel):
    furniture: FurnitureOut

    model_config = ConfigDict(from_attributes=True)


class OrderOut(BaseModel):
    id: int
    email: str
    total: Decimal
    created_at: datetime
    items: list[OrderItemOut]

    model_config = ConfigDict(from_attributes=True)
