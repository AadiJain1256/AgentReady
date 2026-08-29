from dataclasses import dataclass
from typing import Optional

from app.commerce.order import Order

@dataclass
class Checkout:
    order: Order

    customer_name: Optional[str] = None
    customer_email: Optional[str] = None
    customer_phone: Optional[str] = None

    status: str="Ready"

    @ property
    def amount(self) -> float:
        return self.order.total

    def prepare_payment(self):
        if not self.order.items:
            raise ValueError("Cannot checkout an empty order")

        if self.amount<=0:
            raise ValueError("Order amount must be greater than zero")

        return {
            "order_id": self.order.order_id,
            "amount": self.amount,
            "currency": "INR",
            "customer_name": self.customer_name,
            "customer_email": self.customer_email,
            "customer_phone": self.customer_phone,
        }