from app.commerce.cart import Cart
from app.commerce.order import Order
from app.commerce.checkout import Checkout
from app.payment.razorpay_client import RazorpayClient


def test_razorpay_order():

    # 1. Create cart
    product = {
        "source_uniq_id": "TEST-001",
        "name": "Test Running Shoes",
        "selling_price": 1500.00,
    }

    cart = Cart()
    cart.add_product(product)

    # 2. Create order
    order = Order.from_cart(cart)

    # 3. Create checkout
    checkout = Checkout(
        order=order,
        customer_name="Test Customer",
        customer_email="test@example.com",
        customer_phone="9999999999",
    )

    payment_data = checkout.prepare_payment()

    print("\nCreating Razorpay TEST MODE order...")
    print("AgentReady Order ID:", payment_data["order_id"])
    print("Amount:", payment_data["amount"])
    print("Currency:", payment_data["currency"])

    # 4. Create Razorpay order
    razorpay = RazorpayClient()

    razorpay_order = razorpay.create_order(
        amount=payment_data["amount"],
        receipt=payment_data["order_id"],
    )

    print("\nRazorpay Order Created:")
    print("Razorpay Order ID:", razorpay_order["id"])
    print("Amount:", razorpay_order["amount"])
    print("Currency:", razorpay_order["currency"])
    print("Status:", razorpay_order["status"])

    # 5. Verify
    assert razorpay_order["amount"] == 150000
    assert razorpay_order["currency"] == "INR"
    assert razorpay_order["status"] == "created"

    print("\nRazorpay TEST MODE order test passed")


if __name__ == "__main__":
    test_razorpay_order()