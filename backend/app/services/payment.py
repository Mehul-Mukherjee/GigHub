import razorpay
import os

# Initialize Razorpay client
client = razorpay.Client(auth=(
    os.getenv("RAZORPAY_KEY_ID"),
    os.getenv("RAZORPAY_KEY_SECRET")
))


# -----------------------------
# CREATE ORDER (ESCROW HOLD)
# -----------------------------
def create_order(amount: int, currency="INR"):
    order = client.order.create({
        "amount": amount * 100,  # paise
        "currency": currency,
        "payment_capture": 1
    })
    return order


# -----------------------------
# VERIFY PAYMENT
# -----------------------------
def verify_payment(payment_id, order_id, signature):
    return client.utility.verify_payment_signature({
        "razorpay_payment_id": payment_id,
        "razorpay_order_id": order_id,
        "razorpay_signature": signature
    })