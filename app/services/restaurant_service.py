from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.restaurants import Restaurant


# Get All Restaurants
def get_all_restaurants(db: Session):

    restaurants = db.query(Restaurant).all()

    return restaurants


# Get Restaurant By ID
def get_restaurant_by_id(
    db: Session,
    restaurant_id: int
):

    restaurant = db.query(Restaurant).filter(
        Restaurant.restaurant_id == restaurant_id
    ).first()

    if restaurant is None:
        raise HTTPException(
            status_code=404,
            detail="Restaurant Not Found"
        )

    return restaurant