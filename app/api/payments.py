# app/api/payments.py

from fastapi import APIRouter, HTTPException

from app.core.config import settings
from app.schemas.checkout import CheckoutRequest
from app.services.payment_service import PaymentService

router = APIRouter(prefix="/payment", tags=["Payments"])


@router.get("/config")
async def get_config():
    """Return Stripe publishable key for frontend."""
    return {"publishable_key": settings.STRIPE_PUBLISHABLE_KEY}


@router.post("/payg/checkout-session")
async def create_payg_checkout(request: CheckoutRequest):
    try:
        session = PaymentService.create_payg_checkout_session(
            quantity=request.quantity,
            metadata={"user_id": request.user_id, "type": "payg"},
        )

        return {
            "session_id": session.id,
            "url": session.url,
        }

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
