# Day 8 order-dependent test experiment

Each row was run in a fresh Python 3.12 process with the two test IDs passed in the listed order.

| Demo | Run | Test order | Result |
| --- | ---: | --- | --- |
| test_shared_stock | 1 | test_place_order then test_initial_stock | 1 failed, 1 passed in 0.06s |
| test_shared_stock | 2 | test_initial_stock then test_place_order | 2 passed in 0.01s |
| test_shared_stock | 3 | test_place_order then test_initial_stock | 1 failed, 1 passed in 0.05s |
| test_shared_stock | 4 | test_initial_stock then test_place_order | 2 passed in 0.01s |
| test_shared_stock | 5 | test_place_order then test_initial_stock | 1 failed, 1 passed in 0.05s |
| test_shared_stock | 6 | test_initial_stock then test_place_order | 2 passed in 0.01s |
| test_shared_stock | 7 | test_place_order then test_initial_stock | 1 failed, 1 passed in 0.05s |
| test_shared_stock | 8 | test_initial_stock then test_place_order | 2 passed in 0.01s |
| test_shared_stock | 9 | test_place_order then test_initial_stock | 1 failed, 1 passed in 0.05s |
| test_shared_stock | 10 | test_initial_stock then test_place_order | 2 passed in 0.01s |
| test_isolated_stock | 1 | test_place_order then test_initial_stock | 2 passed in 0.02s |
| test_isolated_stock | 2 | test_initial_stock then test_place_order | 2 passed in 0.01s |
| test_isolated_stock | 3 | test_place_order then test_initial_stock | 2 passed in 0.01s |
| test_isolated_stock | 4 | test_initial_stock then test_place_order | 2 passed in 0.01s |
| test_isolated_stock | 5 | test_place_order then test_initial_stock | 2 passed in 0.01s |
| test_isolated_stock | 6 | test_initial_stock then test_place_order | 2 passed in 0.01s |
| test_isolated_stock | 7 | test_place_order then test_initial_stock | 2 passed in 0.01s |
| test_isolated_stock | 8 | test_initial_stock then test_place_order | 2 passed in 0.01s |
| test_isolated_stock | 9 | test_place_order then test_initial_stock | 2 passed in 0.01s |
| test_isolated_stock | 10 | test_initial_stock then test_place_order | 2 passed in 0.01s |

Shared store: 5 passing runs and 5 failing runs. Placing the order first reduces stock to 3, so the next test fails when it expects 5. Isolated store: 10 passing runs. A function-scoped fixture creates a fresh Bookstore for every test.

## Reproduce

Run these commands from the repository root in fresh Python processes. For runs 1, 3, 5, 7, and 9, use the first order. For runs 2, 4, 6, 8, and 10, use the reverse order.

```powershell
python -m pytest -q experiments/flaky/test_shared_stock.py::test_place_order experiments/flaky/test_shared_stock.py::test_initial_stock
python -m pytest -q experiments/flaky/test_shared_stock.py::test_initial_stock experiments/flaky/test_shared_stock.py::test_place_order
python -m pytest -q experiments/flaky/test_isolated_stock.py::test_place_order experiments/flaky/test_isolated_stock.py::test_initial_stock
python -m pytest -q experiments/flaky/test_isolated_stock.py::test_initial_stock experiments/flaky/test_isolated_stock.py::test_place_order
```

Default collection uses only `tests/` through `pytest.ini`. It collected 99 tests, and all 99 passed. The demo uses plain pytest.
