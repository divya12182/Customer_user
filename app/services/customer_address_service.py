from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.customer_address import CustomerAddress
from app.schemas.customer_address import (
    CustomerAddressCreate,
    CustomerAddressUpdate
)
def create_address(db: Session, address: CustomerAddressCreate):

    new_address = CustomerAddress(
        user_id=address.user_id,
        address_line1=address.address_line1,
        address_line2=address.address_line2,
        city=address.city,
        state=address.state,
        pincode=address.pincode,
        latitude=address.latitude,
        longitude=address.longitude,
        address_type=address.address_type
    )

    db.add(new_address)
    db.commit()
    db.refresh(new_address)

    return new_address

def get_all_addresses(db: Session):

    return db.query(CustomerAddress).all()

def get_address_by_id(db: Session, address_id: int):

    address = db.query(CustomerAddress).filter(
        CustomerAddress.address_id == address_id
    ).first()

    if address is None:
        raise HTTPException(
            status_code=404,
            detail="Address not found"
        )

    return address

def update_address(
    db: Session,
    address_id: int,
    updated_address: CustomerAddressUpdate
):

    address = db.query(CustomerAddress).filter(
        CustomerAddress.address_id == address_id
    ).first()

    if address is None:
        raise HTTPException(
            status_code=404,
            detail="Address not found"
        )

    for key, value in updated_address.model_dump(exclude_unset=True).items():
        setattr(address, key, value)

    db.commit()
    db.refresh(address)

    return address

def delete_address(db: Session, address_id: int):

    address = db.query(CustomerAddress).filter(
        CustomerAddress.address_id == address_id
    ).first()

    if address is None:
        raise HTTPException(
            status_code=404,
            detail="Address not found"
        )

    db.delete(address)
    db.commit()

    return {
        "message": "Address deleted successfully"
    }

