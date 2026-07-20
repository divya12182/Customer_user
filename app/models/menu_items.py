from sqlalchemy import Column, Integer, String, Boolean, Numeric, ForeignKey
from app.database import Base


class MenuItem(Base):
    __tablename__ = "menu_items"

    item_id = Column(Integer, primary_key=True, index=True)

    restaurant_id = Column(
        Integer,
        ForeignKey("restaurants.restaurant_id"),
        nullable=False
    )

    item_name = Column(String(100), nullable=False)

    category = Column(String(50))

    description = Column(String)

    price = Column(Numeric(10, 2), nullable=False)

    is_veg = Column(Boolean)

    available = Column(Boolean)

    stock_items = Column(Integer)

    sold_items = Column(Integer)

    created_by = Column(Integer)
    updated_by = Column(Integer)