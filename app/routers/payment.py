from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.payment import PaymentCreate

from app.services import payment_service

router = APIRouter(
    prefix="/payments",
    tags=["Payments"]
)


@router.get("/test")
def test():

    return {
        "message": "Payment Router Working Successfully"
    }


@router.post("/")
def make_payment(
    payment: PaymentCreate,
    db: Session = Depends(get_db)
):

    return payment_service.make_payment(
        db,
        payment
    )


@router.get("/")
def get_all_payments(
    db: Session = Depends(get_db)
):

    return payment_service.get_all_payments(db)


@router.get("/{order_id}")
def get_payment(
    order_id: int,
    db: Session = Depends(get_db)
):

    return payment_service.get_payment(
        db,
        order_id
    )