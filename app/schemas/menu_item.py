from pydantic import BaseModel
from typing import Optional


# Create Menu Item Schema
class MenuItemCreate(BaseModel):
    restaurant_id: int
    category_id: int
    item_name: str
    description: Optional[str] = None
    price: float
    is_veg: bool
    is_available: bool


# Update Menu Item Schema
class MenuItemUpdate(BaseModel):
    category_id: Optional[int] = None
    item_name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    is_veg: Optional[bool] = None
    is_available: Optional[bool] = None


# Response Schema
class MenuItemResponse(BaseModel):
    menu_item_id: int
    restaurant_id: int
    category_id: int
    item_name: str
    description: Optional[str]
    price: float
    is_veg: bool
    is_available: bool

    class Config:
        from_attributes = True