import os

from dotenv import load_dotenv


load_dotenv()


key_id = os.getenv("RAZORPAY_KEY_ID")
key_secret = os.getenv("RAZORPAY_KEY_SECRET")


print("Razorpay Key ID loaded:", bool(key_id))
print("Razorpay Secret loaded:", bool(key_secret))


assert key_id, "RAZORPAY_KEY_ID is missing"
assert key_secret, "RAZORPAY_KEY_SECRET is missing"


print("Razorpay configuration loaded successfully")