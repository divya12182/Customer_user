from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.order import OrderCreate

from app.services import order_service

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


@router.get("/test")
def test():

    return {
        "message": "Order Router Working Successfully"
    }


@router.post("/")
def place_order(
    order: OrderCreate,
    db: Session = Depends(get_db)
):

    return order_service.place_order(
        db,
        order
    )


@router.get("/{user_id}")
def get_orders(
    user_id: int,
    db: Session = Depends(get_db)
):

    return order_service.get_orders(
        db,
        user_id
    )


@router.get("/details/{order_id}")
def get_order(
    order_id: int,
    db: Session = Depends(get_db)
):

    return order_service.get_order(
        db,
        order_id
    )


@router.put("/cancel/{order_id}")
def cancel_order(
    order_id: int,
    db: Session = Depends(get_db)
):

    return order_service.cancel_order(
        db,
        order_id
    )