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


class CustomerAddressResponse(CustomerAddressCreate):
    address_id: int

    class Config:
        from_attributes = True