# app/main.py

import uvicorn
from fastapi import FastAPI

from app.api.payments import router as payment_router
from app.api.webhooks import router as webhooks_router

app = FastAPI(root_path="/api")

app.include_router(payment_router)

app.include_router(webhooks_router)


uvicorn.run(app, host="0.0.0.0", port=8000)
