import os

import razorpay
from dotenv import load_dotenv


load_dotenv()


class RazorpayClient:

    def __init__(self):
        key_id = os.getenv("RAZORPAY_KEY_ID")
        key_secret = os.getenv("RAZORPAY_KEY_SECRET")

        if not key_id or not key_secret:
            raise ValueError(
                "Razorpay credentials are missing from .env"
            )

        self.client = razorpay.Client(
            auth=(key_id, key_secret)
        )

    def create_order(self, amount, receipt):
        """
        Create a Razorpay TEST MODE order.

        Razorpay expects the amount in paise.
        Example:
            ₹1500 -> 150000 paise
        """

        amount_paise = int(round(amount * 100))

        return self.client.order.create(
            {
                "amount": amount_paise,
                "currency": "INR",
                "receipt": receipt,
                "payment_capture": 1,
            }
        )

    def verify_payment_signature(
    self,
        razorpay_order_id,
        razorpay_payment_id,
        razorpay_signature,
        ):
        """
        Verify the Razorpay payment signature.

        Returns:
            True if the signature is valid.
            False if the signature is invalid.
        """
        try:
            self.client.utility.verify_payment_signature(
                {
                    "razorpay_order_id": razorpay_order_id,
                    "razorpay_payment_id": razorpay_payment_id,
                    "razorpay_signature": razorpay_signature,
                }
            )
            return True
        except razorpay.errors.SignatureVerificationError:
            return False