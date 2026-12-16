import pytest

from shop import ledger, players


@pytest.fixture(autouse=True)
def _reset_state():
    players.reset()
    ledger.ENTRIES.clear()
    yield
