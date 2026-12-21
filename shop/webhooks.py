import httpx


def test_webhook(url: str) -> dict:
    response = httpx.post(url, json={"event": "test"}, timeout=2.0)
    return {"url": url, "status": response.status_code}
