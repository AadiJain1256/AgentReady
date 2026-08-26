from dataclasses import dataclass
from typing import Optional

@dataclass
class ProductRequirements:
    query: Optional[str]=None
    max_price: Optional[float]=None
    min_price: Optional[float]=None
    min_rating: Optional[float]=None
    category: Optional[str]=None
    brand: Optional[str]=None