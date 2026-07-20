from pydantic import BaseModel
from typing import Optional


class RestaurantCreate(BaseModel):
    restaurant_name: str
    owner_name: str
    phone: str
    email: str
    address: str
    city: str
    state: str
    pincode: str
    is_active: bool = True


class RestaurantUpdate(BaseModel):
    restaurant_name: Optional[str] = None
    owner_name: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    pincode: Optional[str] = None
    is_active: Optional[bool] = None


class RestaurantResponse(RestaurantCreate):
    restaurant_id: int

    class Config:
        from_attributes = True