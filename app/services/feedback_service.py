from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.feedback import Feedback
from app.schemas.feedback import FeedbackCreate, FeedbackUpdate

def create_feedback(
    db: Session,
    feedback: FeedbackCreate
):

    new_feedback = Feedback(
        user_id=feedback.user_id,
        restaurant_id=feedback.restaurant_id,
        order_id=feedback.order_id,
        rating=feedback.rating,
        review=feedback.review
    )

    db.add(new_feedback)
    db.commit()
    db.refresh(new_feedback)

    return {
        "message": "Feedback Submitted Successfully",
        "data": new_feedback
    }

def get_all_feedback(db: Session):

    return db.query(Feedback).all()

def get_feedback_by_restaurant(
    db: Session,
    restaurant_id: int
):

    feedbacks = db.query(Feedback).filter(
        Feedback.restaurant_id == restaurant_id
    ).all()

    return feedbacks

def update_feedback(
    db: Session,
    feedback_id: int,
    updated_feedback: FeedbackUpdate
):

    feedback = db.query(Feedback).filter(
        Feedback.feedback_id == feedback_id
    ).first()

    if feedback is None:
        raise HTTPException(
            status_code=404,
            detail="Feedback Not Found"
        )

    update_data = updated_feedback.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(feedback, key, value)

    db.commit()
    db.refresh(feedback)

    return {
        "message": "Feedback Updated Successfully",
        "data": feedback
    }

def delete_feedback(
    db: Session,
    feedback_id: int
):

    feedback = db.query(Feedback).filter(
        Feedback.feedback_id == feedback_id
    ).first()

    if feedback is None:
        raise HTTPException(
            status_code=404,
            detail="Feedback Not Found"
        )

    db.delete(feedback)
    db.commit()

    return {
        "message": "Feedback Deleted Successfully"
    }
