class TestBun:
    def test_get_name_returns_bun_name(self, bun):
        assert bun.get_name() == "Кунжутная булка"

    def test_get_price_returns_bun_price(self, bun):
        assert bun.get_price() == 125.5
