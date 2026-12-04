# Day 6 pricing mutants

Baseline code: `bookstore/pricing.py` at fix commit `e9d4d72` (`Fix D1: include 10000 cents in the premium discount`). The file is unchanged through `3becc8b`. Python 3.12.13. Date: 2026-12-04.

Command, from the repository root:

```
python experiments/mutation/run_pricing_mutants.py
```

The script applies one mutant, writes `experiments/mutation/patches/M-P#.patch`, runs the starter suite and the expanded suite separately, then restores `bookstore/pricing.py`. No mutant is left in the application and none is committed.

Suites:

- starter: `python -m pytest tests/test_starter.py -v`
- expanded: `python -m pytest tests/test_pricing.py tests/test_orders.py -v`

Raw output is in `evidence/Day6-Ece-pricing-mutants/`.

| ID | Operator | Line | Original | Mutant | Starter | Expanded | Killing test | Class |
|---|---|---|---|---|---|---|---|---|
| M-P1 | relational | 4 | `subtotal >= 10000` | `subtotal > 10000` | survived | killed, 4 failed | `test_discount_rate_partitions[R-P2-10000-premium]` | killed |
| M-P2 | relational | 16 | `subtotal >= 15000` | `subtotal > 15000` | survived | killed, 7 failed | `test_shipping_fee_partitions[R-P5-15000-premium-express]` | killed |
| M-P3 | arithmetic | 27 | `subtotal - discount` | `subtotal + discount` | survived | killed, 12 failed | `test_premium_10001_floors_discount_and_total_is_9001` | killed |
| M-P4 | Boolean | 4 | `premium and subtotal >= 10000` | `premium or subtotal >= 10000` | survived | killed, 21 failed | `test_discount_rate_partitions[R-P2-0-premium]` | killed |
| M-P5 | constant | 5 | `return 15` | `return 16` | survived | killed, 18 failed | `test_discount_rate_partitions[R-P2-10000-premium]` | killed |
| M-P6 | constant | 19 | `return 500` | `return 501` | survived | killed, 18 failed | `test_shipping_fee_partitions[R-P5-0-premium-express]` | killed |

All six are non-equivalent: each changes a result the expanded suite asserts. None was invalid or timed out. A starter survival is not equivalence.

Scores for this first run:

- Starter: killed 0, non-equivalent survived 6. Score = 0 / (0 + 6) × 100 = 0%.
- Expanded: killed 6, non-equivalent survived 0. Score = 6 / (6 + 0) × 100 = 100%.

The expanded suite leaves no surviving pricing mutant in this set, so no extra pricing test is required for these six.
