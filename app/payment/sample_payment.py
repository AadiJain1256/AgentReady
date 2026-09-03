from uuid import uuid4


DEMO_PIN = "1234"


def process_sample_payment(order, pin: str):
    """
    Process a simulated payment for the AgentReady demo.

    No real money is involved.
    """

    if pin != DEMO_PIN:
        return {
            "success": False,
            "payment_id": None,
            "message": "Invalid demo PIN.",
        }

    order.mark_paid()

    return {
        "success": True,
        "payment_id": f"DEMO_PAY_{uuid4().hex[:12]}",
        "message": "Demo payment successful.",
    }