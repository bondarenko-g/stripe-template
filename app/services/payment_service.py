#app/services/payment_service.py

from app.core.config import settings
from app.core.stripe_client import stripe

APP_URL = settings.APP_URL

class PaymentService:
    """
    Create a Stripe checkout session for pay-as-you-go payments.
    """
    @staticmethod
    def create_payg_checkout_session(quantity: int, metadata: dict):
        session = stripe.checkout.Session.create(
            mode="payment",
            line_items=[{
                "price": settings.PRICE_PAYG,
                "quantity": quantity,
            }],
            success_url=f"{APP_URL}/sucess?session_id={{CHECKOUT_SESSION_ID}}",
            cancel_url=f"{APP_URL}/cancel",
            metadata=metadata
        )
        return session
    
    @staticmethod
    def create_subscription_checkout_session(metadata: dict):
        """
        Create a Stripe checkout session for subscriptions.
        """
        session = stripe.checkout.Session.create(
            mode="subscription",
            line_items=[{
                "price": settings.PRICE_SUB,
                "quantity": 1,
            }],
            success_url=f"{APP_URL}/sucess?session_id={{CHECKOUT_SESSION_ID}}",
            cancel_url=f"{APP_URL}/cancel",
            metadata=metadata
        )
        return session

    @staticmethod
    def construct_event(payload: bytes, sig_header: str, webhook_secret: str):
        """
        Verify and construct a Stripe webhook event.
        """
        return stripe.Webhook.construct_event(
            payload,
            sig_header,
            webhook_secret
        )