from sqlalchemy import Column, Integer, String, Numeric, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.database import Base


class Payment(Base):
    __tablename__ = "payments"

    payment_id = Column(Integer, primary_key=True, index=True)

    order_id = Column(
        Integer,
        ForeignKey("orders.order_id"),
        nullable=False
    )

    user_id = Column(
        Integer,
        ForeignKey("users.user_id"),
        nullable=False
    )

    payment_method = Column(String(30))

    transaction_id = Column(String(100))

    amount = Column(Numeric(10,2))

    payment_status = Column(String(20))

    payment_date = Column(DateTime, server_default=func.now())

    created_by = Column(Integer)
    updated_by = Column(Integer)