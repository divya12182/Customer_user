from pydantic import BaseModel
from typing import Optional


class FeedbackCreate(BaseModel):
    user_id: int
    restaurant_id: int
    rating: int
    review: Optional[str] = None


class FeedbackUpdate(BaseModel):
    rating: Optional[int] = None
    review: Optional[str] = None


class FeedbackResponse(BaseModel):
    feedback_id: int
    user_id: int
    restaurant_id: int
    rating: int
    review: Optional[str]

    class Config:
        from_attributes = True