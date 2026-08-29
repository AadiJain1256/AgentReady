from app.commerce.cart import Cart
from app.commerce.order import Order


def test_order():

    product = {
        "source_uniq_id": "TEST-001",
        "name": "Test Running Shoes",
        "selling_price": 1500.00,
    }

    # Create cart
    cart = Cart()
    cart.add_product(product, quantity=2)

    print("\nCart:")
    print("Items:", len(cart.items))
    print("Total:", cart.total)

    # Convert cart to order
    order = Order.from_cart(cart)

    print("\nOrder:")
    print("Order ID:", order.order_id)
    print("Status:", order.status)
    print("Payment Status:", order.payment_status)

    print("\nOrder Items:")

    for item in order.items:
        print(
            item.name,
            "| Price:", item.price,
            "| Quantity:", item.quantity,
            "| Subtotal:", item.subtotal,
        )

    print("\nOrder Total:", order.total)

    # Verify
    assert len(order.items) == 1
    assert order.items[0].quantity == 2
    assert order.items[0].subtotal == 3000.00
    assert order.total == 3000.00
    assert order.status == "CREATED"
    assert order.payment_status == "PENDING"

    print("\nOrder test passed")


if __name__ == "__main__":
    test_order()