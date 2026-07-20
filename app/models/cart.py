from sqlalchemy import Column, Integer, ForeignKey
from app.database import Base


class Cart(Base):
    __tablename__ = "carts"

    cart_id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.user_id"),
        nullable=False,
        unique=True
    )

    created_by = Column(Integer)
    updated_by = Column(Integer)