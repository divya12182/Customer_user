from pydantic import BaseModel

class OrderCreate(BaseModel):
    user_id: int
    restaurant_id: int
    address_id: int
    subtotal: float
    tax: float
    delivery_fee: float
    total_amount: float

class OrderUpdate(BaseModel):
    order_status: str