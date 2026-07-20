from sqlalchemy import Column, Integer, String, Time, ForeignKey
from app.database import Base


class Restaurant(Base):
    __tablename__ = "restaurants"

    restaurant_id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False)

    restaurant_name = Column(String(100), nullable=False)

    street = Column(String(150))
    area = Column(String(100))
    city = Column(String(50))
    district = Column(String(50))
    state = Column(String(50))
    country = Column(String(50))
    pincode = Column(String(10))
    landmark = Column(String(100))

    opening_time = Column(Time)
    closing_time = Column(Time)

    status = Column(String(20))

    created_by = Column(Integer)
    updated_by = Column(Integer)