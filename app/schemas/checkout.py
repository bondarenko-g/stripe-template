# app/schemas/checkout.py

from pydantic import BaseModel


class CheckoutRequest(BaseModel):
    user_id: str
    quantity: int = 1
