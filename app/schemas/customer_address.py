from pydantic import BaseModel
from typing import Optional


class CustomerAddressCreate(BaseModel):
    user_id: int
    address_type: str
    contact_name: str
    contact_phone: str
    street: str
    area: str
    city: str
    district: str
    state: str
    country: str
    pincode: str
    landmark: Optional[str] = None
    is_default: bool = False


class CustomerAddressUpdate(BaseModel):
    address_type: Optional[str] = None
    contact_name: Optional[str] = None
    contact_phone: Optional[str] = None
    street: Optional[str] = None
    area: Optional[str] = None
    city: Optional[str] = None
    district: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    pincode: Optional[str] = None
    landmark: Optional[str] = None
    is_default: Optional[bool] = None


class CustomerAddressResponse(CustomerAddressCreate):
    address_id: int

    class Config:
        from_attributes = True