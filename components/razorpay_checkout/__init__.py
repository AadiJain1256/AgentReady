from .checkout import razorpay_checkout


def checkout(
    key_id,
    amount,
    order_id,
    key=None,
):
    return razorpay_checkout(
        data={
            "key": key_id,
            "amount": amount,
            "order_id": order_id,
        },
        on_payment_change=lambda: None,
        on_failure_change=lambda: None,
        key=key,
    )