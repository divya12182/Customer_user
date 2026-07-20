from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.services import restaurant_service

router = APIRouter(
    prefix="/restaurants",
    tags=["Restaurants"]
)


# Test API
@router.get("/test")
def test():

    return {
        "message": "Restaurant Router Working Successfully"
    }


# Get All Restaurants
@router.get("/")
def get_restaurants(
    db: Session = Depends(get_db)
):

    return restaurant_service.get_all_restaurants(db)


# Get Restaurant By ID
@router.get("/{restaurant_id}")
def get_restaurant(
    restaurant_id: int,
    db: Session = Depends(get_db)
):

    return restaurant_service.get_restaurant_by_id(
        db,
        restaurant_id
    )