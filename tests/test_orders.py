from copy import deepcopy

import pytest

from bookstore.orders import Bookstore


@pytest.mark.parametrize(
    ("quantity", "unit_price", "expected_stock", "expected_total"),
    [
        pytest.param(1, 2000, 4, 3000, id="minimum-quantity"),
        pytest.param(1, 1, 4, 1001, id="minimum-unit-price"),
        pytest.param(4, 2000, 1, 9000, id="one-below-stock"),
        pytest.param(5, 2000, 0, 11000, id="exact-stock"),
    ],
)
def test_place_valid_order(quantity, unit_price, expected_stock, expected_total):
    shop = Bookstore({"A": 5})

    total = shop.place("O1", "A", quantity, unit_price)

    assert total == expected_total
    assert shop.stock == {"A": expected_stock}
    assert shop.orders["O1"] == {
        "sku": "A",
        "quantity": quantity,
        "total": expected_total,
        "status": "PLACED",
    }


@pytest.mark.parametrize(
    ("stock", "sku", "quantity", "unit_price"),
    [
        pytest.param(5, "A", 0, 2000, id="zero-quantity"),
        pytest.param(5, "A", -1, 2000, id="negative-quantity"),
        pytest.param(5, "A", 1, -1, id="negative-unit-price"),
        pytest.param(5, "A", 1, 0, id="zero-unit-price"),
        pytest.param(0, "A", 1, 2000, id="zero-stock"),
        pytest.param(5, "A", 6, 2000, id="one-above-stock"),
        pytest.param(5, "B", 1, 2000, id="unknown-sku"),
    ],
)
def test_place_invalid_order_keeps_stock_and_orders(stock, sku, quantity, unit_price):
    shop = Bookstore({"A": stock})
    stock_before = shop.stock.copy()
    orders_before = deepcopy(shop.orders)

    with pytest.raises(ValueError):
        shop.place("O1", sku, quantity, unit_price)

    assert shop.stock == stock_before
    assert shop.orders == orders_before


def test_duplicate_order_id_keeps_original_order_and_stock():
    shop = Bookstore({"A": 5})
    shop.place("O1", "A", 1, 2000)
    stock_before = shop.stock.copy()
    orders_before = deepcopy(shop.orders)

    with pytest.raises(ValueError):
        shop.place("O1", "A", 2, 2000)

    assert shop.stock == stock_before
    assert shop.orders == orders_before


def test_ship_placed_order_keeps_stock_unchanged():
    shop = Bookstore({"A": 5})
    shop.place("O1", "A", 2, 2000)

    shop.ship("O1")

    assert shop.orders["O1"]["status"] == "SHIPPED"
    assert shop.stock == {"A": 3}


def test_cancel_placed_order_restores_stock():
    shop = Bookstore({"A": 5})
    shop.place("O1", "A", 2, 2000)

    shop.cancel("O1")

    assert shop.orders["O1"]["status"] == "CANCELLED"
    assert shop.stock == {"A": 5}


@pytest.mark.parametrize("prepare", ["ship", "cancel"], ids=["shipped", "cancelled"])
@pytest.mark.parametrize("operation", ["ship", "cancel"])
def test_terminal_order_rejects_transition_without_changes(prepare, operation):
    shop = Bookstore({"A": 5})
    shop.place("O1", "A", 2, 2000)
    getattr(shop, prepare)("O1")
    stock_before = shop.stock.copy()
    orders_before = deepcopy(shop.orders)

    with pytest.raises(ValueError):
        getattr(shop, operation)("O1")

    assert shop.stock == stock_before
    assert shop.orders == orders_before


@pytest.mark.parametrize("operation", ["ship", "cancel"])
def test_unknown_order_id_raises_key_error_without_changes(operation):
    shop = Bookstore({"A": 5})
    shop.place("O1", "A", 2, 2000)
    stock_before = shop.stock.copy()
    orders_before = deepcopy(shop.orders)

    with pytest.raises(KeyError):
        getattr(shop, operation)("O2")

    assert shop.stock == stock_before
    assert shop.orders == orders_before
