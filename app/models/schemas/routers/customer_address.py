from fastapi import APIRouter

router = APIRouter(
    prefix="/customer/address",
    tags=["Customer Address"]
)
@router.get("/")
def test():
    return {
        "message": "Customer Address Router Working Successfully"
    }