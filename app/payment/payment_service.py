from app.payment.razorpay_client import RazorpayClient


class PaymentService:

    def __init__(self):
        self.razorpay = RazorpayClient()

    def verify_and_mark_paid(
        self,
        order,
        razorpay_order_id,
        razorpay_payment_id,
        razorpay_signature,
    ):
        """
        Verify a Razorpay payment and mark the AgentReady
        order as PAID only when:

        1. The Razorpay order belongs to this AgentReady order.
        2. The Razorpay signature is valid.
        """

        if not order.razorpay_order_id:
            raise ValueError(
                "Order has no associated Razorpay order"
            )

        if razorpay_order_id != order.razorpay_order_id:
            return False

        verified = self.razorpay.verify_payment_signature(
            razorpay_order_id=razorpay_order_id,
            razorpay_payment_id=razorpay_payment_id,
            razorpay_signature=razorpay_signature,
        )

        if not verified:
            return False

        order.mark_paid()

        return True