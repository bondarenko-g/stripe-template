# Stripe template for FastAPI

## Installation

```bash
git clone https://github.com/bondarenko-g/stripe-template.git && cd stripe-template

# Install dependencies
pip install -r requirements.txt

# If you use uv:
uv sync
```

# Environment Configuration
Create a `.env` file based on `.env.example`
```env
STRIPE_SECRET_KEY = "YOUR_STRIPE_SECRET_KEY"
STRIPE_PUBLISHABLE_KEY = "YOUR_STRIPE_PUBLISHABLE_KEY"
STRIPE_WEBHOOK_SECRET = "YOUR_STRIPE_WEBHOOK_SECRET"
```

# Running the application
Start FastAPI development server:
```bash
uvicorn app.main:app --reload
```

You can alternatively run via `main.py`:
```bash
python3 -m app.main
```

The app will be available at:
```
http://0.0.0.0:8000
```

The docs will be available at:
```
http://0.0.0.0:8000/docs
```

# Testing Webhooks Locally
Install the Stripe CLI and log in:
```
stripe login
```

Forward Stripe events to your local application:
```
stripe listen --forward-to localhost:8000/api/webhook
```

The command will output a webhook signing secret similar to:
```
whsec_xxxxxxxxxxxxxxxxxxxxxxxxx
```

Use this value for:
```
STRIPE_WEBHOOK_SECRET="whsec_xxxxxxxxxxxxxxxxxxxxxxxxx"
```

# Environment Variables Not Loading

Verify that:

- The .env file exists in the project root.
- Environment variables are loaded during application startup.
- Variable names match exactly.