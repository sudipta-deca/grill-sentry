import httpx
import pytest

from shop import payments, settings

PROVIDER_MAX_LATENCY_SECONDS = 0.45


def test_gem_packs_loaded():
    assert payments.GEM_PACKS["gems_small"]["gems"] == 50


def test_default_timeout_covers_provider_latency():
    assert settings.PAYMENT_TIMEOUT_SECONDS > PROVIDER_MAX_LATENCY_SECONDS


def _patch_transport(monkeypatch, handler):
    real_client = httpx.AsyncClient

    def factory(*args, **kwargs):
        kwargs["transport"] = httpx.MockTransport(handler)
        return real_client(*args, **kwargs)

    monkeypatch.setattr(payments.httpx, "AsyncClient", factory)


async def test_checkout_succeeds(monkeypatch):
    def handler(request):
        return httpx.Response(200, json={"charge_id": "ch_1", "status": "succeeded"})

    _patch_transport(monkeypatch, handler)
    player = {"id": "p1", "gems": 40}
    result = await payments.checkout(player, "gems_small")
    assert result == {"pack": "gems_small", "charge": "ch_1", "gems": 90}


async def test_checkout_timeout_raises_unavailable(monkeypatch):
    def handler(request):
        raise httpx.ReadTimeout("timed out", request=request)

    _patch_transport(monkeypatch, handler)
    player = {"id": "p1", "gems": 40}
    with pytest.raises(payments.PaymentProviderUnavailable):
        await payments.checkout(player, "gems_small")
    assert player["gems"] == 40
