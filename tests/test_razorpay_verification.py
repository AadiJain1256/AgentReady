from app.payment.razorpay_client import RazorpayClient


def main():
    razorpay_client = RazorpayClient()

    result = razorpay_client.verify_payment_signature(
        razorpay_order_id="order_test123",
        razorpay_payment_id="pay_test123",
        razorpay_signature="invalid_signature",
    )

    print("Verification result:", result)

    assert result is False

    print("Invalid signature correctly rejected.")


if __name__ == "__main__":
    main()