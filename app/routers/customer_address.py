from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.customer_address import (
    CustomerAddressCreate,
    CustomerAddressUpdate
)

from app.services import customer_address_service

router = APIRouter(
    prefix="/customer/address",
    tags=["Customer Address"]
)


# Test API
@router.get("/test")
def test():
    return {
        "message": "Customer Address Router Working Successfully"
    }


# Create Address
@router.post("/")
def create_address(
    address: CustomerAddressCreate,
    db: Session = Depends(get_db)
):
    return customer_address_service.create_address(
        db,
        address
    )


# Get All Addresses
@router.get("/")
def get_all_addresses(
    db: Session = Depends(get_db)
):
    return customer_address_service.get_all_addresses(db)


# Get Address By ID
@router.get("/{address_id}")
def get_address_by_id(
    address_id: int,
    db: Session = Depends(get_db)
):
    return customer_address_service.get_address_by_id(
        db,
        address_id
    )


# Update Address
@router.put("/{address_id}")
def update_address(
    address_id: int,
    address: CustomerAddressUpdate,
    db: Session = Depends(get_db)
):
    return customer_address_service.update_address(
        db,
        address_id,
        address
    )


# Delete Address
@router.delete("/{address_id}")
def delete_address(
    address_id: int,
    db: Session = Depends(get_db)
):
    return customer_address_service.delete_address(
        db,
        address_id
    )