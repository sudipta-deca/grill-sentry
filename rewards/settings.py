import os

SENTRY_DSN = os.getenv("SENTRY_DSN_REWARDS", "")
RELEASE = os.getenv("APP_RELEASE", "dev")
ENVIRONMENT = os.getenv("APP_ENV", "local")
