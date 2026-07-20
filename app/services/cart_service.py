from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.cart import Cart
from app.schemas.cart import CartCreate, CartUpdate

def add_to_cart(
    db: Session,
    cart: CartCreate
):

    new_cart = Cart(
        user_id=cart.user_id,
        menu_item_id=cart.menu_item_id,
        quantity=cart.quantity
    )

    db.add(new_cart)
    db.commit()
    db.refresh(new_cart)

    return {
        "message": "Item Added Successfully",
        "data": new_cart
    }

def get_cart(
    db: Session,
    user_id: int
):

    cart_items = db.query(Cart).filter(
        Cart.user_id == user_id
    ).all()

    return cart_items

def update_cart(
    db: Session,
    cart_id: int,
    cart: CartUpdate
):

    cart_item = db.query(Cart).filter(
        Cart.cart_id == cart_id
    ).first()

    if cart_item is None:
        raise HTTPException(
            status_code=404,
            detail="Cart Item Not Found"
        )

    cart_item.quantity = cart.quantity

    db.commit()
    db.refresh(cart_item)

    return {
        "message": "Cart Updated Successfully",
        "data": cart_item
    }

def delete_cart(
    db: Session,
    cart_id: int
):

    cart_item = db.query(Cart).filter(
        Cart.cart_id == cart_id
    ).first()

    if cart_item is None:
        raise HTTPException(
            status_code=404,
            detail="Cart Item Not Found"
        )

    db.delete(cart_item)
    db.commit()

    return {
        "message": "Cart Item Deleted Successfully"
    }