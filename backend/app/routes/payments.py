from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import SessionLocal
from app.services.payment import create_order, verify_payment

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# -----------------------------
# CREATE ESCROW ORDER
# -----------------------------
@router.post("/create-order")
def create_payment_order(amount: int):
    order = create_order(amount)

    return {
        "order_id": order["id"],
        "amount": order["amount"],
        "currency": order["currency"],
        "status": "created"
    }


# -----------------------------
# VERIFY PAYMENT AFTER SUCCESS
# -----------------------------
@router.post("/verify")
def verify(payment_id: str, order_id: str, signature: str):
    try:
        verify_payment(payment_id, order_id, signature)
        return {"status": "payment_verified"}
    except Exception:
        return {"status": "verification_failed"}