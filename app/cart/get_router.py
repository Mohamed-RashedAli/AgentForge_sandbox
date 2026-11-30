from typing import List

from fastapi import APIRouter, Depends, Header
from pydantic import BaseModel, Field

router = APIRouter()


class CartItem(BaseModel):
    id: str
    product_id: str
    quantity: int = Field(ge=1)
    unit_price: float = Field(ge=0)
    total_price: float = Field(ge=0)


class CartResponse(BaseModel):
    items: List[CartItem] = []
    subtotal: float = Field(ge=0)
    taxes: float = Field(ge=0)
    total: float = Field(ge=0)


def get_current_user(authorization: str = Header(...)):
    # Simple placeholder: treat the Authorization header value as user identifier
    return {"user_id": authorization}


@router.get("/", response_model=CartResponse)
def get_cart(current_user: dict = Depends(get_current_user)):
    # Placeholder implementation: empty cart
    return CartResponse(items=[], subtotal=0.0, taxes=0.0, total=0.0)
