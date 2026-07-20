from pydantic import BaseModel
from typing import Optional


class CartCreate(BaseModel):
    user_id: int


class CartUpdate(BaseModel):
    user_id: Optional[int] = None


class CartResponse(BaseModel):
    cart_id: int
    user_id: int

    class Config:
        from_attributes = True


class CartItemCreate(BaseModel):
    cart_id: int
    item_id: int
    quantity: int


class CartItemUpdate(BaseModel):
    quantity: int


class CartItemResponse(BaseModel):
    cart_item_id: int
    cart_id: int
    item_id: int
    quantity: int

    class Config:
        from_attributes = True