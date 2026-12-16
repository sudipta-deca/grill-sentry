import os

SENTRY_DSN = os.getenv("SENTRY_DSN_SHOP", "")
RELEASE = os.getenv("APP_RELEASE", "dev")
ENVIRONMENT = os.getenv("APP_ENV", "local")

REWARDS_URL = os.getenv("REWARDS_URL", "http://127.0.0.1:8002")
DB_URL = os.getenv("SHOP_DB_URL", "sqlite:///./shop.db")
