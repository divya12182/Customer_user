from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.payments import Payment
from app.schemas.payment import PaymentCreate

def make_payment(
    db: Session,
    payment: PaymentCreate
):

    new_payment = Payment(
        order_id=payment.order_id,
        payment_method=payment.payment_method,
        payment_status="Success",
        transaction_id=payment.transaction_id,
        amount=payment.amount
    )

    db.add(new_payment)
    db.commit()
    db.refresh(new_payment)

    return {
        "message": "Payment Successful",
        "data": new_payment
    }

def get_payment(
    db: Session,
    order_id: int
):

    payment = db.query(Payment).filter(
        Payment.order_id == order_id
    ).first()

    if payment is None:
        raise HTTPException(
            status_code=404,
            detail="Payment Not Found"
        )

    return payment

def get_all_payments(db: Session):

    return db.query(Payment).all()

