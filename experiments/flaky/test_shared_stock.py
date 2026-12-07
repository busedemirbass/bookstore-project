from bookstore.orders import Bookstore


shop = Bookstore({"A": 5})


def test_place_order():
    shop.place("O1", "A", 2, 2000)
    assert shop.stock == {"A": 3}


def test_initial_stock():
    assert shop.stock == {"A": 5}
