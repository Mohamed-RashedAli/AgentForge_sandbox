from typing import Annotated

from fastapi import APIRouter, Path
from pydantic import BaseModel, Field

router = APIRouter(prefix="/cart/items", tags=["cart"])

# In‑memory store for cart items – placeholder implementation
# Structure: {item_id: {"id": str, "product_id": str, "quantity": int, "unit_price": float, "total_price": float}}
_CART_ITEMS: dict[str, dict] = {}

class UpdateCartItemRequest(BaseModel):
    quantity: int = Field(..., ge=0, description="New quantity for the cart item")

class CartItem(BaseModel):
    id: str
    product_id: str
    quantity: int
    unit_price: float
    total_price: float

@router.patch("/{item_id}", response_model=CartItem)
def update_cart_item(
    item_id: Annotated[str, Path(description="The ID of the cart item to update")],
    payload: UpdateCartItemRequest,
) -> CartItem:
    # Retrieve existing item; raise 404 if not found
    if item_id not in _CART_ITEMS:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Cart item not found")
    item = _CART_ITEMS[item_id]
    # Update quantity and recalculate total price
    item["quantity"] = payload.quantity
    item["total_price"] = round(item["unit_price"] * payload.quantity, 2)
    return CartItem(**item)
