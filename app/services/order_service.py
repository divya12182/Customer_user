from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.orders import Order
from app.schemas.order import OrderCreate

def place_order(
    db: Session,
    order: OrderCreate
):

    new_order = Order(
        user_id=order.user_id,
        restaurant_id=order.restaurant_id,
        address_id=order.address_id,
        subtotal=order.subtotal,
        tax=order.tax,
        delivery_fee=order.delivery_fee,
        total_amount=order.total_amount,
        order_status="Pending"
    )

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    return {
        "message": "Order Placed Successfully",
        "data": new_order
    }

def get_orders(
    db: Session,
    user_id: int
):

    orders = db.query(Order).filter(
        Order.user_id == user_id
    ).all()

    return orders

def get_order(
    db: Session,
    order_id: int
):

    order = db.query(Order).filter(
        Order.order_id == order_id
    ).first()

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order Not Found"
        )

    return order

def cancel_order(
    db: Session,
    order_id: int
):

    order = db.query(Order).filter(
        Order.order_id == order_id
    ).first()

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order Not Found"
        )

    order.order_status = "Cancelled"

    db.commit()
    db.refresh(order)

    return {
        "message": "Order Cancelled Successfully",
        "data": order
    }



