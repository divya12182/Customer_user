from sqlalchemy import Column, Integer, String, Numeric, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.database import Base


class Order(Base):
    __tablename__ = "orders"

    order_id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.user_id"),
        nullable=False
    )

    restaurant_id = Column(
        Integer,
        ForeignKey("restaurants.restaurant_id"),
        nullable=False
    )

    address_id = Column(
        Integer,
        ForeignKey("customer_addresses.address_id"),
        nullable=False
    )

    order_status = Column(String(30), default="Pending")

    subtotal = Column(Numeric(10,2), nullable=False)

    tax = Column(Numeric(10,2), nullable=False)

    delivery_fee = Column(Numeric(10,2), nullable=False)

    total_amount = Column(Numeric(10,2), nullable=False)

    order_date = Column(DateTime, server_default=func.now())

    created_by = Column(Integer)
    updated_by = Column(Integer)