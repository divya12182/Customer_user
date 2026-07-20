from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.services import menu_service

router = APIRouter(
    prefix="/menu",
    tags=["Menu"]
)


# Test API
@router.get("/test")
def test():
    return {
        "message": "Menu Router Working Successfully"
    }


# Get All Menu Items
@router.get("/")
def get_all_menu_items(
    db: Session = Depends(get_db)
):

    return menu_service.get_all_menu_items(db)


# Get Menu Item By ID
@router.get("/{menu_item_id}")
def get_menu_item(
    menu_item_id: int,
    db: Session = Depends(get_db)
):

    return menu_service.get_menu_item_by_id(
        db,
        menu_item_id
    )


# Get Menu By Restaurant
@router.get("/restaurant/{restaurant_id}")
def get_restaurant_menu(
    restaurant_id: int,
    db: Session = Depends(get_db)
):

    return menu_service.get_menu_by_restaurant(
        db,
        restaurant_id
    )