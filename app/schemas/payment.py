from pydantic import BaseModel

class PaymentCreate(BaseModel):
    user_id: int
    order_id: int
    payment_method: str
    transaction_id: str
    amount: float