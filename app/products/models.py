from pydantic import BaseModel
from typing import List, Optional

class ProductItem(BaseModel):
    id: str
    name: str
    category: str
    description: str
    price: float
    image_url: str

class ProductSearchResult(BaseModel):
    items: List[ProductItem]
    next_cursor: Optional[str] = None

# Sample in‑memory product data
_SAMPLE_PRODUCTS = [
    ProductItem(
        id="1",
        name="Apple iPhone",
        category="electronics",
        description="Smartphone from Apple",
        price=999.99,
        image_url="http://example.com/iphone.jpg",
    ),
    ProductItem(
        id="2",
        name="Banana",
        category="food",
        description="Fresh banana",
        price=0.5,
        image_url="http://example.com/banana.jpg",
    ),
    # Additional sample products can be added here
]

def _filter_products(q: Optional[str], category: Optional[str]) -> List[ProductItem]:
    result = _SAMPLE_PRODUCTS
    if q:
        lower_q = q.lower()
        result = [p for p in result if lower_q in p.name.lower() or lower_q in p.description.lower()]
    if category:
        result = [p for p in result if p.category == category]
    return result

def get_products(
    q: Optional[str],
    category: Optional[str],
    cursor: Optional[str],
    limit: int,
) -> ProductSearchResult:
    filtered = _filter_products(q, category)
    start = int(cursor) if cursor and cursor.isdigit() else 0
    end = start + limit
    items = filtered[start:end]
    next_cursor = str(end) if end < len(filtered) else None
    return ProductSearchResult(items=items, next_cursor=next_cursor)
