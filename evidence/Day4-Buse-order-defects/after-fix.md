# D2 and D3 after the fixes

The original failure records stay in `exact-stock.md` and `cancel-shipped.md`. This file records the same tests on the corrected code.

- **Commit** `e49e68fd35a4800e994cc0f808c57adc374cad74`
- **Date** 2026-12-03
- **Python** 3.12.13
- **D2** `test_place_valid_order[exact-stock]` passes. Ordering all five units is accepted. `test_place_invalid_order_keeps_stock_and_orders[one-above-stock]` still rejects one unit too many.
- **D3** `test_terminal_order_rejects_transition_without_changes[cancel-shipped]` passes. A shipped order cannot be cancelled. `test_cancel_placed_order_restores_stock` still restores stock once, and a second cancellation still raises `ValueError`.

Full output: `after-fix-same-tests-pass.txt`. Result: 7 passed.
