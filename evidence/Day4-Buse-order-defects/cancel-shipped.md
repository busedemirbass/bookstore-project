# Shipped orders can be cancelled

- **Requirements** `R-O3` and `R-O7` require rejection of cancellation after shipping. `R-O4` describes stock restoration for a valid cancellation.
- **Test** `test_terminal_order_rejects_transition_without_changes[cancel-shipped]`
- **Observed on** Commit `48ddc60`, Python 3.12, on 2026-12-03.

## Reproduce

From the repository root with its test dependencies installed, run:

```powershell
python -m pytest -q 'tests/test_orders.py::test_terminal_order_rejects_transition_without_changes[cancel-shipped]'
```

The test starts with five units of SKU `A`, places order `O1` for two units, ships it, and then calls `shop.cancel("O1")` on that store.

**Expected.** The cancellation raises `ValueError`. The order remains `SHIPPED`, stock stays at three units, and all order records remain unchanged.

**Actual.** Pytest reports `DID NOT RAISE <class 'ValueError'>`. A separate run confirmed that the order changed from `SHIPPED` to `CANCELLED` and stock increased from three units to five.

**Proposed fix.** In `Bookstore.cancel`, check that the order is `PLACED` before changing stock or status. Re-run the shipped-order cancellation, valid cancellation, and repeated cancellation tests.
