from app.commerce.order import Order, OrderItem
from app.payment.sample_payment import process_sample_payment


def create_test_order():
    return Order(
        items=[
            OrderItem(
                product_id="TEST_001",
                name="Test Product",
                price=1000.0,
                quantity=1,
            )
        ]
    )


# Test 1: correct demo PIN
order = create_test_order()

result = process_sample_payment(
    order,
    "1234",
)

print("SUCCESS TEST")
print("Result:", result)
print("Payment Status:", order.payment_status)
print("Order Status:", order.status)


# Test 2: incorrect demo PIN
order = create_test_order()

result = process_sample_payment(
    order,
    "9999",
)

print("\nFAILURE TEST")
print("Result:", result)
print("Payment Status:", order.payment_status)
print("Order Status:", order.status)