# app/api/webhooks.py

import stripe
from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import PlainTextResponse

from app.core.config import settings
from app.services.payment_service import PaymentService

router = APIRouter(prefix="/webhooks")


@router.post("", include_in_schema=False)
async def stripe_webhook(request: Request):
    payload = await request.body()
    sig_header = request.headers.get("Stripe-Signature")

    try:
        event = PaymentService.construct_event(
            payload, sig_header, settings.STRIPE_WEBHOOK_SECRET
        )

    except ValueError:
        raise HTTPException(400, "Invalid payload")
    except stripe.error.SignatureVerificationError:
        raise HTTPException(400, "Invalid signature")

    print(event)

    event_type = event["type"]
    event_data = event["data"]["object"]

    if event_type == "checkout.session.completed":
        metadata = event_data.metadata or {}
        user_id = metadata.get("user_id")
        payment_type = metadata.get("type")

        # Update database
        # Mark order paid
        # Give user things and stuff

    elif event_type == "customer.subscription.created":
        subscription = event_data

        # Update database
        # Mark order paid

    elif event_type == "customer.subscription.deleted":
        # Subscription cancelled
        subscription = event_data

        # No more services, no more nothing for the user
        # Update database

    elif event_type == "invoice.payment_failed":
        # Ignoring
        invoice = event_data

    return PlainTextResponse("ok", status_code=200)
