import logging

import sentry_sdk


def init_sentry(dsn: str, release: str, environment: str, service: str) -> None:
    logging.basicConfig(level=logging.INFO)
    if not dsn:
        return
    sentry_sdk.init(
        dsn=dsn,
        release=release,
        environment=environment,
        traces_sample_rate=1.0,
        send_default_pii=False,
        enable_logs=True,
    )
    sentry_sdk.set_tag("service", service)
