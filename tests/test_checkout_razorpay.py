from app.commerce.order import Order, OrderItem
from app.commerce.checkout import Checkout


def main():
    order = Order(
        items=[
            OrderItem(
                product_id="TEST_PRODUCT",
                name="AgentReady Test Product",
                price=100.0,
                quantity=1,
            )
        ]
    )

    checkout = Checkout(
        order=order,
        customer_name="Test Customer",
        customer_email="test@example.com",
        customer_phone="9999999999",
    )

    razorpay_order = checkout.create_razorpay_order()

    print("Razorpay Order ID:", razorpay_order["id"])
    print("Razorpay Amount:", razorpay_order["amount"])
    print("Razorpay Currency:", razorpay_order["currency"])
    print("Razorpay Status:", razorpay_order["status"])

    print(
        "Order stored Razorpay ID:",
        order.razorpay_order_id
    )

    assert order.razorpay_order_id == razorpay_order["id"]

    print("Checkout → Razorpay integration successful.")


if __name__ == "__main__":
    main()