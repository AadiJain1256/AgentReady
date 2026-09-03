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

    razorpay_order = checkout.create_razorpay_order()

    print("Razorpay Order ID:", razorpay_order["id"])
    print("AgentReady stored ID:", order.razorpay_order_id)

    print("\nComplete this order through Razorpay TEST Checkout.")
    print("Then enter the three values returned by Razorpay.\n")

    payment_id = input("razorpay_payment_id: ").strip()
    returned_order_id = input("razorpay_order_id: ").strip()
    signature = input("razorpay_signature: ").strip()

    payment_service = PaymentService()

    result = payment_service.verify_and_mark_paid(
        order=order,
        razorpay_order_id=returned_order_id,
        razorpay_payment_id=payment_id,
        razorpay_signature=signature,
    )

    print("\nVerification result:", result)
    print("Order status:", order.status)
    print("Payment status:", order.payment_status)

    if result:
        print("Payment verified successfully.")
        print("Order marked as PAID.")
    else:
        print("Payment verification failed.")
        print("Order remains unpaid.")


if __name__ == "__main__":
    main()