from helpers.user_data import BunData
from praktikum.bun import Bun

class TestBun:

    def test_get_name(self):
        bun_data = BunData.buns[0]
        bun = Bun(bun_data["name"], bun_data["price"])
        assert bun.get_name() == bun_data["name"]

    def test_get_price(self):
        bun_data = BunData.buns[1]
        bun = Bun(bun_data["name"], bun_data["price"])
        assert bun.get_price() == bun_data["price"]