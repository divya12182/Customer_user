from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from app.database import Base


class CustomerAddress(Base):
    __tablename__ = "customer_addresses"

    address_id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False)

    address_type = Column(String(30))

    contact_name = Column(String(100))
    contact_phone = Column(String(15))

    street = Column(String(150))
    area = Column(String(100))
    city = Column(String(50))
    district = Column(String(50))
    state = Column(String(50))
    country = Column(String(50))
    pincode = Column(String(10))
    landmark = Column(String(100))

    is_default = Column(Boolean, default=False)

    created_by = Column(Integer)
    updated_by = Column(Integer)