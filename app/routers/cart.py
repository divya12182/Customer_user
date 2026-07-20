from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas.cart import (
    CartCreate,
    CartUpdate
)

from app.services import cart_service

router = APIRouter(
    prefix="/cart",
    tags=["Cart"]
)


@router.get("/test")
def test():
    return {
        "message": "Cart Router Working Successfully"
    }


@router.post("/")
def add_cart(
    cart: CartCreate,
    db: Session = Depends(get_db)
):

    return cart_service.add_to_cart(
        db,
        cart
    )


@router.get("/{user_id}")
def get_cart(
    user_id: int,
    db: Session = Depends(get_db)
):

    return cart_service.get_cart(
        db,
        user_id
    )


@router.put("/{cart_id}")
def update_cart(
    cart_id: int,
    cart: CartUpdate,
    db: Session = Depends(get_db)
):

    return cart_service.update_cart(
        db,
        cart_id,
        cart
    )


@router.delete("/{cart_id}")
def delete_cart(
    cart_id: int,
    db: Session = Depends(get_db)
):

    return cart_service.delete_cart(
        db,
        cart_id
    )