from fastapi import APIRouter, Response

router = APIRouter(prefix="/cart/items", tags=["cart"])


@router.delete("/{item_id}")
async def delete_cart_item(item_id: int) -> Response:
    """Delete a cart line item.

    Returns HTTP 204 No Content on success.
    """
    # Placeholder implementation: actual deletion logic should be added here.
    return Response(status_code=204)
