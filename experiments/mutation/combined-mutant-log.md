# Day 7 combined mutation analysis

These are the initial Day 6 results from the [pricing experiments](pricing-mutant-log.md) and [order experiments](order-mutant-log.md). Each row represents one patch applied independently. The starter suite contains `tests/test_starter.py`. The expanded suite contains `tests/test_pricing.py` and `tests/test_orders.py`.

| Mutant | Operator | Temporary change | Starter | Expanded | Targeted check and owner |
| --- | --- | --- | --- | --- | --- |
| M-P1 | Relational | Exclude 10,000 from the premium discount threshold | Survived | Killed | Ece: `test_discount_rate_partitions[R-P2-10000-premium]` checks the 15% rate at equality. |
| M-P2 | Relational | Exclude 15,000 from free shipping | Survived | Killed | Ece: `test_shipping_fee_partitions[R-P5-15000-premium-express]` checks free shipping at equality. |
| M-P3 | Arithmetic | Add the discount to the subtotal | Survived | Killed | Ece: `test_premium_10001_floors_discount_and_total_is_9001` checks the calculated total. |
| M-P4 | Boolean | Use OR in the premium discount condition | Survived | Killed | Ece: `test_discount_rate_partitions[R-P2-0-premium]` checks the lower premium rate. |
| M-P5 | Constant | Change the 15% discount to 16% | Survived | Killed | Ece: `test_discount_rate_partitions[R-P2-10000-premium]` checks the exact rate. |
| M-P6 | Constant | Change the premium shipping fee from 500 to 501 | Survived | Killed | Ece: `test_shipping_fee_partitions[R-P5-0-premium-express]` checks the exact fee. |
| M-O1 | Relational | Reject orders that exactly match stock | Survived | Killed | Buse: `test_place_valid_order[exact-stock]` checks acceptance at equality. |
| M-O2 | Arithmetic | Add stock when placing an order | Killed | Killed | Buse: `test_place_valid_order[minimum-quantity]` checks the stock reduction. The starter test `test_order_reduces_stock` also kills it. |
| M-O3 | Boolean | Combine the quantity and price checks with AND | Survived | Killed | Buse: `test_place_invalid_order_keeps_stock_and_orders[zero-unit-price]` checks rejection when only price is invalid. |
| M-O4 | Constant | Give new orders SHIPPED status | Survived | Killed | Buse: `test_place_valid_order[minimum-quantity]` checks the initial PLACED status. |
| M-O5 | Relational | Invert the shipping status guard | Survived | Killed | Buse: `test_ship_placed_order_keeps_stock_unchanged` checks that a placed order can ship. |
| M-O6 | Arithmetic | Subtract stock again when cancelling | Survived | Killed | Buse: `test_cancel_placed_order_restores_stock` checks that cancellation restores stock. |

| Module | Valid mutants | Starter score | Expanded score |
| --- | ---: | ---: | ---: |
| Pricing | 6 | 0/6 (0%) | 6/6 (100%) |
| Orders | 6 | 1/6 (16.7%) | 6/6 (100%) |
| Combined | 12 | 1/12 (8.3%) | 12/12 (100%) |

All 12 mutants are valid and non-equivalent because each produces an observable difference caught by the expanded suite. The 11 starter survivors have an existing targeted check and module owner in the table. The expanded suite has zero surviving mutants, so this set generates zero new test assignments.
