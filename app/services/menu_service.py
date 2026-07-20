from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.menu_items import MenuItem

def get_all_menu_items(db: Session):

    menu_items = db.query(MenuItem).all()

    return menu_items

def get_menu_item_by_id(
    db: Session,
    menu_item_id: int
):

    menu_item = db.query(MenuItem).filter(
        MenuItem.menu_item_id == menu_item_id
    ).first()

    if menu_item is None:
        raise HTTPException(
            status_code=404,
            detail="Menu Item Not Found"
        )

    return menu_item

def get_menu_by_restaurant(
    db: Session,
    restaurant_id: int
):

    menu_items = db.query(MenuItem).filter(
        MenuItem.restaurant_id == restaurant_id
    ).all()

    if not menu_items:
        raise HTTPException(
            status_code=404,
            detail="No Menu Items Found"
        )

    return menu_items