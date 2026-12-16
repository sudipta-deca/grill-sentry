from shop import payments


def test_gem_packs_loaded():
    assert payments.GEM_PACKS["gems_small"]["gems"] == 50
