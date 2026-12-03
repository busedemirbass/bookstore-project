# Exact-stock orders are rejected

- **Requirement** `R-O1` permits an order whose quantity equals the available stock.
- **Test** `test_place_valid_order[exact-stock]`
- **Observed on** Commit `48ddc60`, Python 3.12, on 2026-12-03.

## Reproduce

From the repository root with its test dependencies installed, run:

```powershell
python -m pytest -q 'tests/test_orders.py::test_place_valid_order[exact-stock]'
```

The test initializes SKU `A` with five units and places order `O1` for five units at 2,000 cents each.

**Expected.** The order is accepted, stock becomes zero, and the order is stored as `PLACED` with a total of 11,000 cents.

**Actual.** The test reports one failure. `Bookstore.place` raises `ValueError: insufficient stock` at `bookstore/orders.py:15` before storing the order.

**Proposed fix.** In `Bookstore.place`, change `quantity >= self.stock[sku]` to `quantity > self.stock[sku]`. Re-run the exact-stock and one-above-stock tests to verify that the boundary is accepted and quantities above it are still rejected.
