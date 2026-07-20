from fastapi import FastAPI

from app.database import Base, engine

# Import models
from app.models import *

# Import routers
from app.auth import router as auth_router
from app.routers import customer_address
from app.routers import restaurant
from app.routers import menu
from app.routers import cart
from app.routers import order
from app.routers import payment
from app.routers import feedback



Base.metadata.create_all(bind=engine)

app = FastAPI()


# Register Router
app.include_router(auth_router.router)
app.include_router(customer_address.router)
app.include_router(restaurant.router)
app.include_router(menu.router)
app.include_router(cart.router)
app.include_router(order.router)
app.include_router(payment.router)
app.include_router(feedback.router)


@app.get("/")
def home():
    return {
        "message": "Customer Backend API is Running Successfully"
    }