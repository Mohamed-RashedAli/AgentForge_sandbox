from fastapi import APIRouter, Query
from typing import Annotated, Optional

from .models import ProductSearchResult, get_products

router = APIRouter(prefix="/products", tags=["products"])

@router.get("/", response_model=ProductSearchResult)
def search_products(
    q: Annotated[Optional[str], Query(description="Search term")] = None,
    category: Annotated[Optional[str], Query(description="Category filter")] = None,
    cursor: Annotated[Optional[str], Query(description="Pagination cursor")] = None,
    limit: Annotated[int, Query(ge=1, le=100, description="Number of items")] = 20,
) -> ProductSearchResult:
    return get_products(q=q, category=category, cursor=cursor, limit=limit)
