# D1. Premium discount misses the 10,000 cent boundary

- **Requirement** R-P2. A premium customer receives 15% when the subtotal is at least 10,000 cents, and 10% otherwise.
- **Tests** `test_discount_rate_partitions[R-P2-10000-premium]`, `test_discount_rate_partitions[R-P4-10000-premium-coupon-does-not-stack]`, `test_premium_between_10000_and_14999_gets_15_percent_and_pays_500[R-P2-R-P5-10000]`, `test_premium_between_10000_and_14999_gets_15_percent_and_pays_500[R-P5-10000-express-ignored]`
- **Observed on** 2026-12-03, Python 3.12.13, commit `9d3a155`. `bookstore/pricing.py` is unchanged from baseline `2280181`.

## Expected

`discount_rate(10000, True, False)` is 15. A coupon does not change that rate, so `discount_rate(10000, True, True)` is also 15. The discount amount is 1,500 cents. Shipping for a premium customer at this subtotal is 500 cents. The order total is 9,000 cents, including when express is selected.

## Actual

The four tests fail on `assert 10 == 15`. Observed calls:

- `discount_rate(10000, True, False)` returns 10
- `discount_rate(10000, True, True)` returns 10
- `shipping_fee(10000, True, False)` returns 500
- `order_total(10000, True, False, False)` returns 9,500
- `order_total(10000, True, False, True)` returns 9,500

`discount_rate` uses `subtotal > 10000` for the 15% rate. The value 10,000 therefore takes the later premium branch and returns 10%.

## Proposed correction

In `discount_rate`, treat a subtotal of 10,000 cents as the premium threshold: change `subtotal > 10000` to `subtotal >= 10000`. Leave the tests and the shipping rule unchanged.

The full expanded-suite output is `pytest-expanded-on-original-pricing.txt`. Result: 4 failed, 73 passed.
