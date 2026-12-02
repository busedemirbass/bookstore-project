import pytest

from bookstore.pricing import discount_rate, order_total, shipping_fee


@pytest.mark.parametrize(
    ('subtotal', 'premium', 'coupon', 'express'),
    [
        pytest.param(-1, False, False, False, id='R-P1-negative-plain'),
        pytest.param(-1, True, True, True, id='R-P1-negative-all-flags'),
    ],
)
def test_negative_subtotal_raises(subtotal, premium, coupon, express):
    with pytest.raises(ValueError):
        discount_rate(subtotal, premium, coupon)
    with pytest.raises(ValueError):
        shipping_fee(subtotal, premium, express)
    with pytest.raises(ValueError):
        order_total(subtotal, premium, coupon, express)


@pytest.mark.parametrize(
    ('subtotal', 'premium', 'coupon', 'expected'),
    [
        pytest.param(0, True, False, 10, id='R-P2-0-premium'),
        pytest.param(0, True, True, 10, id='R-P4-0-premium-coupon-does-not-stack'),
        pytest.param(0, False, True, 5, id='R-P3-0-coupon'),
        pytest.param(0, False, False, 0, id='R-P3-0-no-coupon'),
        pytest.param(9999, True, False, 10, id='R-P2-9999-premium'),
        pytest.param(9999, True, True, 10, id='R-P4-9999-premium-coupon-does-not-stack'),
        pytest.param(9999, False, True, 5, id='R-P3-9999-coupon'),
        pytest.param(9999, False, False, 0, id='R-P3-9999-no-coupon'),
        pytest.param(10000, True, False, 15, id='R-P2-10000-premium'),
        pytest.param(10000, True, True, 15, id='R-P4-10000-premium-coupon-does-not-stack'),
        pytest.param(10000, False, True, 5, id='R-P3-10000-coupon'),
        pytest.param(10000, False, False, 0, id='R-P3-10000-no-coupon'),
        pytest.param(10001, True, False, 15, id='R-P2-10001-premium'),
        pytest.param(10001, True, True, 15, id='R-P4-10001-premium-coupon-does-not-stack'),
        pytest.param(10001, False, True, 5, id='R-P3-10001-coupon'),
        pytest.param(10001, False, False, 0, id='R-P3-10001-no-coupon'),
        pytest.param(14999, True, False, 15, id='R-P2-14999-premium'),
        pytest.param(14999, True, True, 15, id='R-P4-14999-premium-coupon-does-not-stack'),
        pytest.param(14999, False, True, 5, id='R-P3-14999-coupon'),
        pytest.param(14999, False, False, 0, id='R-P3-14999-no-coupon'),
        pytest.param(15000, True, False, 15, id='R-P2-15000-premium'),
        pytest.param(15000, True, True, 15, id='R-P4-15000-premium-coupon-does-not-stack'),
        pytest.param(15000, False, True, 5, id='R-P3-15000-coupon'),
        pytest.param(15000, False, False, 0, id='R-P3-15000-no-coupon'),
        pytest.param(15001, True, False, 15, id='R-P2-15001-premium'),
        pytest.param(15001, True, True, 15, id='R-P4-15001-premium-coupon-does-not-stack'),
        pytest.param(15001, False, True, 5, id='R-P3-15001-coupon'),
        pytest.param(15001, False, False, 0, id='R-P3-15001-no-coupon'),
    ],
)
def test_discount_rate_partitions(subtotal, premium, coupon, expected):
    assert discount_rate(subtotal, premium, coupon) == expected


@pytest.mark.parametrize(
    ('subtotal', 'premium', 'express', 'expected'),
    [
        pytest.param(0, True, True, 500, id='R-P5-0-premium-express'),
        pytest.param(0, True, False, 500, id='R-P5-0-premium'),
        pytest.param(0, False, True, 1500, id='R-P5-0-express'),
        pytest.param(0, False, False, 1000, id='R-P5-0-standard'),
        pytest.param(9999, True, True, 500, id='R-P5-9999-premium-express'),
        pytest.param(9999, True, False, 500, id='R-P5-9999-premium'),
        pytest.param(9999, False, True, 1500, id='R-P5-9999-express'),
        pytest.param(9999, False, False, 1000, id='R-P5-9999-standard'),
        pytest.param(10000, True, True, 500, id='R-P5-10000-premium-express'),
        pytest.param(10000, True, False, 500, id='R-P5-10000-premium'),
        pytest.param(10000, False, True, 1500, id='R-P5-10000-express'),
        pytest.param(10000, False, False, 1000, id='R-P5-10000-standard'),
        pytest.param(10001, True, True, 500, id='R-P5-10001-premium-express'),
        pytest.param(10001, True, False, 500, id='R-P5-10001-premium'),
        pytest.param(10001, False, True, 1500, id='R-P5-10001-express'),
        pytest.param(10001, False, False, 1000, id='R-P5-10001-standard'),
        pytest.param(14999, True, True, 500, id='R-P5-14999-premium-express'),
        pytest.param(14999, True, False, 500, id='R-P5-14999-premium'),
        pytest.param(14999, False, True, 1500, id='R-P5-14999-express'),
        pytest.param(14999, False, False, 1000, id='R-P5-14999-standard'),
        pytest.param(15000, True, True, 0, id='R-P5-15000-premium-express'),
        pytest.param(15000, True, False, 0, id='R-P5-15000-premium'),
        pytest.param(15000, False, True, 0, id='R-P5-15000-express'),
        pytest.param(15000, False, False, 0, id='R-P5-15000-standard'),
        pytest.param(15001, True, True, 0, id='R-P5-15001-premium-express'),
        pytest.param(15001, True, False, 0, id='R-P5-15001-premium'),
        pytest.param(15001, False, True, 0, id='R-P5-15001-express'),
        pytest.param(15001, False, False, 0, id='R-P5-15001-standard'),
    ],
)
def test_shipping_fee_partitions(subtotal, premium, express, expected):
    assert shipping_fee(subtotal, premium, express) == expected


def test_premium_10001_floors_discount_and_total_is_9001():
    """R-P6. 10001 * 15% is 1500.15, rounded down to 1500. Shipping is 500."""
    assert discount_rate(10001, True, False) == 15
    assert discount_rate(10001, True, True) == 15
    assert shipping_fee(10001, True, False) == 500
    assert order_total(10001, True, False, False) == 9001
    assert order_total(10001, True, True, False) == 9001


def test_premium_15000_shipping_follows_original_subtotal():
    """R-P5 and R-P6. Discounted amount is 12750, and shipping stays 0."""
    assert discount_rate(15000, True, False) == 15
    assert shipping_fee(15000, True, False) == 0
    assert shipping_fee(15000, True, True) == 0
    assert shipping_fee(15000, False, True) == 0
    assert order_total(15000, True, False, False) == 12750
    assert order_total(15000, True, True, True) == 12750


@pytest.mark.parametrize(
    ('subtotal', 'express', 'total'),
    [
        pytest.param(10000, False, 9000, id='R-P2-R-P5-10000'),
        pytest.param(10000, True, 9000, id='R-P5-10000-express-ignored'),
        pytest.param(10001, False, 9001, id='R-P2-R-P5-10001'),
        pytest.param(14999, False, 13250, id='R-P2-R-P6-14999-floors-to-2249'),
        pytest.param(14999, True, 13250, id='R-P5-14999-express-ignored'),
    ],
)
def test_premium_between_10000_and_14999_gets_15_percent_and_pays_500(
    subtotal, express, total
):
    assert discount_rate(subtotal, True, False) == 15
    assert discount_rate(subtotal, True, True) == 15
    assert shipping_fee(subtotal, True, express) == 500
    assert order_total(subtotal, True, False, express) == total


@pytest.mark.parametrize(
    ('subtotal', 'premium', 'coupon', 'express', 'expected'),
    [
        pytest.param(0, True, False, False, 500, id='R-P6-0-premium'),
        pytest.param(0, False, True, True, 1500, id='R-P6-0-coupon-express'),
        pytest.param(0, False, False, False, 1000, id='R-P6-0-standard'),
        pytest.param(9999, True, False, False, 9500, id='R-P6-9999-premium'),
        pytest.param(9999, False, True, False, 10500, id='R-P6-9999-coupon'),
        pytest.param(9999, False, False, True, 11499, id='R-P6-9999-express'),
        pytest.param(10000, False, True, False, 10500, id='R-P6-10000-coupon'),
        pytest.param(10000, False, False, True, 11500, id='R-P6-10000-express'),
        pytest.param(15000, False, True, True, 14250, id='R-P6-15000-coupon'),
        pytest.param(15000, False, False, False, 15000, id='R-P6-15000-standard'),
        pytest.param(15001, True, False, False, 12751, id='R-P6-15001-premium-floors'),
        pytest.param(15001, False, False, True, 15001, id='R-P6-15001-express-still-free'),
    ],
)
def test_order_total_at_boundaries(subtotal, premium, coupon, express, expected):
    assert order_total(subtotal, premium, coupon, express) == expected
