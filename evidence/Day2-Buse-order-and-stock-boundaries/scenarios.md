# Order and stock boundary scenarios

Source: Section 4 of the project instructions and the shared requirement list (`R-O1`, `R-O2`, and `R-O5`). Monetary values are in cents.

Each row starts with a fresh `Bookstore`. Unless specified, stock is `{"A": 5}`, there are no stored orders, and the request uses order ID `O1`, SKU `A`, quantity 1, and unit price 2,000. For every rejected request, compare both stock and stored orders with their state immediately before the request.

| Scenario | Input or setup | Requirements | Expected result |
| --- | --- | --- | --- |
| Zero quantity | Quantity 0 | R-O1, R-O2 | `ValueError`; stock and orders unchanged. |
| Minimum valid quantity | Quantity 1 | R-O1, R-O5 | Accepted; stock becomes 4 and the order is stored. |
| Negative unit price | Unit price −1 | R-O1, R-O2 | `ValueError`; stock and orders unchanged. |
| Zero unit price | Unit price 0 | R-O1, R-O2 | `ValueError`; stock and orders unchanged. |
| Minimum valid unit price | Unit price 1 | R-O1, R-O5 | Accepted; stock becomes 4 and the order is stored. |
| Existing SKU with zero stock | Stock `{"A": 0}`, quantity 1 | R-O1, R-O2 | `ValueError`; stock remains 0 and orders are unchanged. |
| One below available stock | Quantity 4 | R-O1, R-O5 | Accepted; stock becomes 1 and the order is stored. |
| Exactly available stock | Quantity 5 | R-O1, R-O5 | Accepted; stock becomes 0 and the order is stored. |
| One above available stock | Quantity 6 | R-O1, R-O2 | `ValueError`; stock and orders unchanged. |
| Unknown SKU | Request SKU `B` | R-O1, R-O2 | `ValueError`; stock stays `{"A": 5}` and orders are unchanged. |
| Duplicate order ID | Place `O1` for one unit, then request two more units using `O1` | R-O1, R-O2 | `ValueError` on the second request; stock remains 4 and the original `O1` record is unchanged. |
