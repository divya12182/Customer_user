from sqlalchemy import Column, Integer, ForeignKey
from app.database import Base


class CartItem(Base):
    __tablename__ = "cart_items"

    cart_item_id = Column(Integer, primary_key=True, index=True)

    cart_id = Column(
        Integer,
        ForeignKey("carts.cart_id"),
        nullable=False
    )

    item_id = Column(
        Integer,
        ForeignKey("menu_items.item_id"),
        nullable=False
    )

    quantity = Column(Integer, default=1)

    created_by = Column(Integer)
    updated_by = Column(Integer)