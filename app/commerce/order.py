from dataclasses import dataclass, field
from typing import List
from uuid import uuid4


@dataclass
class OrderItem:
    product_id: str
    name: str
    price: float
    quantity: int

    @property
    def subtotal(self):
        return self.price * self.quantity


@dataclass
class Order:
    items: List[OrderItem] = field(default_factory=list)

    order_id: str = field(
        default_factory=lambda: str(uuid4())
    )
    razorpay_order_id: str | None = None

    status: str = "CREATED"

    payment_status: str = "PENDING"

    @property
    def total(self):
        return sum(
            item.subtotal
            for item in self.items
        )

    @classmethod
    def from_cart(cls, cart):
        items = []

        for cart_item in cart.items:
            product = cart_item.product

            items.append(
                OrderItem(
                    product_id=product["source_uniq_id"],
                    name=product["name"],
                    price=float(
                        product["selling_price"]
                    ),
                    quantity=cart_item.quantity,
                )
            )

        return cls(items=items)

    def mark_paid(self):
        """
        Mark the order as paid.

        This method should only be called after
        successful backend payment verification.
        """

        if self.payment_status == "PAID":
            return

        self.payment_status = "PAID"
        self.status = "PAID"