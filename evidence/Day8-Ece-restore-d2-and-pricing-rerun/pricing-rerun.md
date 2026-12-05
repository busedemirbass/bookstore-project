# Day 8 pricing mutant repeat

The temporary D2 fault is restored before this repeat: `bookstore/orders.py` again uses `quantity > self.stock[sku]`. `bookstore/pricing.py` is still the D1 fix from `e9d4d72`. Python 3.12.13. Date: 2026-12-05.

The six mutants are the same set as Day 6. Patches in `experiments/mutation/patches/` were not rewritten. Raw output is in this folder. No mutant was left in the application.

Command, from the repository root, after the restore:

```
python experiments/mutation/run_pricing_mutants.py
```

That command writes into the Day 6 folder. This repeat used the same mutant list and the same two suites, and wrote the text files here instead:

- starter: `python -m pytest tests/test_starter.py -v`
- expanded: `python -m pytest tests/test_pricing.py tests/test_orders.py -v`

| ID | Operator | Starter | Expanded | First killing test | Class |
|---|---|---|---|---|---|
| M-P1 | relational | survived | killed, 4 failed | `test_discount_rate_partitions[R-P2-10000-premium]` | killed |
| M-P2 | relational | survived | killed, 7 failed | `test_shipping_fee_partitions[R-P5-15000-premium-express]` | killed |
| M-P3 | arithmetic | survived | killed, 12 failed | `test_premium_10001_floors_discount_and_total_is_9001` | killed |
| M-P4 | Boolean | survived | killed, 21 failed | `test_discount_rate_partitions[R-P2-0-premium]` | killed |
| M-P5 | constant | survived | killed, 18 failed | `test_discount_rate_partitions[R-P2-10000-premium]` | killed |
| M-P6 | constant | survived | killed, 18 failed | `test_shipping_fee_partitions[R-P5-0-premium-express]` | killed |

All six remain non-equivalent. None was invalid or timed out.

Repeat scores, same formula as Day 6:

- Starter: killed 0, non-equivalent survived 6. Score = 0 / (0 + 6) × 100 = 0%.
- Expanded: killed 6, non-equivalent survived 0. Score = 6 / (6 + 0) × 100 = 100%.

The counts and the first killing test match the Day 6 run. No extra pricing test was added.

The restore is the commit that adds this folder and returns `orders.py` to `quantity > self.stock[sku]`. Its message is `Restore D2 after the controlled red CI run`.
