from sqlalchemy import Column, Integer, String, ForeignKey, TIMESTAMP
from sqlalchemy.orm import relationship

from app.database import Base


class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, index=True)

    role_id = Column(Integer, ForeignKey("roles.role_id"))

    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50))

    email = Column(String(100), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)

    phone = Column(String(15))

    created_by = Column(Integer)
    created_at = Column(TIMESTAMP)
    updated_by = Column(Integer)
    updated_at = Column(TIMESTAMP)

    role = relationship("Role")