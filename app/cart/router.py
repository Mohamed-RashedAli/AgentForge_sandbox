from fastapi import APIRouter, Depends, status
from pydantic import BaseModel, Field
from uuid import uuid4
from typing import Annotated

router = APIRouter(prefix="/cart", tags=["cart"])


class CartItemCreate(BaseModel):
    product_id: str = Field(..., description="Product identifier")
    quantity: int = Field(..., gt=0, description="Quantity to add")


class CartItemResponse(BaseModel):
    id: str
    product_id: str
    quantity: int
    unit_price: float
    total_price: float


def get_current_user_id() -> str:
    # Placeholder: in a real application, retrieve the authenticated user ID
    return "anonymous"


@router.post("/items", response_model=CartItemResponse, status_code=status.HTTP_201_CREATED)
def add_to_cart(
    item: CartItemCreate,
    user_id: Annotated[str, Depends(get_current_user_id)],
) -> CartItemResponse:
    # Placeholder unit price; in a real app, fetch from product service/database
    unit_price = 0.0
    total_price = unit_price * item.quantity
    return CartItemResponse(
        id=str(uuid4()),
        product_id=item.product_id,
        quantity=item.quantity,
        unit_price=unit_price,
        total_price=total_price,
    )
