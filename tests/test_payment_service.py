from app.commerce.order import Order
from app.payment.payment_service import PaymentService


def main():
    order = Order()

    payment_service = PaymentService()

    result = payment_service.verify_and_mark_paid(
        order=order,
        razorpay_order_id="order_invalid_test",
        razorpay_payment_id="pay_invalid_test",
        razorpay_signature="invalid_signature",
    )

    print("Verification result:", result)
    print("Order status:", order.status)
    print("Payment status:", order.payment_status)

    assert result is False
    assert order.status == "CREATED"
    assert order.payment_status == "PENDING"

    print("Invalid payment correctly rejected.")
    print("Order was NOT marked as PAID.")


if __name__ == "__main__":
    main()