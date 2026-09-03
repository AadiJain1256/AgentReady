from app.commerce.order import Order, OrderItem
from app.commerce.checkout import Checkout
from app.payment.payment_service import PaymentService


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

    checkout = Checkout(order=order)
    checkout.create_razorpay_order()

    payment_service = PaymentService()

    result = payment_service.verify_and_mark_paid(
        order=order,
        razorpay_order_id="different_razorpay_order",
        razorpay_payment_id="test_payment",
        razorpay_signature="test_signature",
    )

    print("Verification result:", result)
    print("Order status:", order.status)
    print("Payment status:", order.payment_status)

    assert result is False
    assert order.status == "CREATED"
    assert order.payment_status == "PENDING"

    print("Order mismatch correctly rejected.")
    print("Order was NOT marked as PAID.")


if __name__ == "__main__":
    main()