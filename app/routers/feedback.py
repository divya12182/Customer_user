from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.feedback import (
    FeedbackCreate,
    FeedbackUpdate
    
)

from app.services import feedback_service

router = APIRouter(
    prefix="/feedback",
    tags=["Feedback"]
)


@router.get("/test")
def test():

    return {
        "message": "Feedback Router Working Successfully"
    }


@router.post("/")
def create_feedback(
    feedback: FeedbackCreate,
    db: Session = Depends(get_db)
):

    return feedback_service.create_feedback(
        db,
        feedback
    )


@router.get("/")
def get_all_feedback(
    db: Session = Depends(get_db)
):

    return feedback_service.get_all_feedback(db)


@router.get("/restaurant/{restaurant_id}")
def get_feedback_by_restaurant(
    restaurant_id: int,
    db: Session = Depends(get_db)
):

    return feedback_service.get_feedback_by_restaurant(
        db,
        restaurant_id
    )


@router.put("/{feedback_id}")
def update_feedback(
    feedback_id: int,
    feedback: FeedbackUpdate,
    db: Session = Depends(get_db)
):

    return feedback_service.update_feedback(
        db,
        feedback_id,
        feedback
    )


@router.delete("/{feedback_id}")
def delete_feedback(
    feedback_id: int,
    db: Session = Depends(get_db)
):

    return feedback_service.delete_feedback(
        db,
        feedback_id
    )