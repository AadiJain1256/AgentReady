from dataclasses import dataclass, field
from typing import List, Dict, Any


@dataclass
class CartItem:
    product: Dict[str, Any]
    quantity: int = 1

    @property
    def subtotal(self):
        return float(self.product["selling_price"]) * self.quantity


@dataclass
class Cart:
    items: List[CartItem] = field(default_factory=list)

    def add_product(
        self,
        product: Dict[str, Any],
        quantity: int = 1,
    ):
        if quantity <= 0:
            raise ValueError("Quantity must be greater than 0")

        for item in self.items:
            if (
                item.product["source_uniq_id"]
                == product["source_uniq_id"]
            ):
                item.quantity += quantity
                return

        self.items.append(
            CartItem(
                product=product,
                quantity=quantity,
            )
        )

    def remove_product(self, product_id: str):
        self.items = [
            item
            for item in self.items
            if item.product["source_uniq_id"] != product_id
        ]

    @property
    def total(self):
        return sum(
            item.subtotal
            for item in self.items
        )

    def clear(self):
        self.items.clear()