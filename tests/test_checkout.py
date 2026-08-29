from app.commerce.cart import Cart
from app.commerce.order import Order
from app.commerce.checkout import Checkout


def test_checkout():

    product = {
        "source_uniq_id": "TEST-001",
        "name": "Test Running Shoes",
        "selling_price": 1500.00,
    }

    # Create cart
    cart = Cart()
    cart.add_product(product, quantity=2)

    # Create order
    order = Order.from_cart(cart)

    # Create checkout
    checkout = Checkout(
        order=order,
        customer_name="Test Customer",
        customer_email="test@example.com",
        customer_phone="9999999999",
    )

    # Prepare payment
    payment_data = checkout.prepare_payment()

    print("\nCheckout:")
    print("Order ID:", payment_data["order_id"])
    print("Amount:", payment_data["amount"])
    print("Currency:", payment_data["currency"])
    print("Customer:", payment_data["customer_name"])
    print("Email:", payment_data["customer_email"])

    # Verify
    assert payment_data["order_id"] == order.order_id
    assert payment_data["amount"] == 3000.00
    assert payment_data["currency"] == "INR"
    assert payment_data["customer_name"] == "Test Customer"

    print("\nCheckout test passed")


if __name__ == "__main__":
    test_checkout()