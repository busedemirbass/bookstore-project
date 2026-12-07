# Day 6 order mutation results

The corrected base commit was `04946e4`. All 99 tests passed on Python 3.12.14 before the first mutation and after restoring the last mutation.

Run each patch individually from the repository root using `git apply experiments/mutation/patches/M-O1.patch`, replacing the ID as needed. Restore the source with `git apply -R` using the same patch after both runs. Full test output for each run is in [Day 6 evidence](../../evidence/Day6-Buse-order-mutants/).

- Starter suite: `python -m pytest -q tests/test_starter.py`
- Expanded suite: `python -m pytest -q tests/test_pricing.py tests/test_orders.py`

| Mutant | Operator type | Change | Starter result | Expanded result |
| --- | --- | --- | --- | --- |
| M-O1 | Relational | Reject orders equal to stock by replacing > with >= | Survived (2 passed) | Killed (1 failed, 96 passed) |
| M-O2 | Arithmetic | Increase stock on order placement | Killed (1 failed, 1 passed) | Killed (6 failed, 91 passed) |
| M-O3 | Boolean | Join quantity and price checks with and | Survived (2 passed) | Killed (2 failed, 95 passed) |
| M-O4 | Constant replacement | Start new orders as SHIPPED | Survived (2 passed) | Killed (10 failed, 87 passed) |
| M-O5 | Relational | Invert the shipping status check | Survived (2 passed) | Killed (4 failed, 93 passed) |
| M-O6 | Arithmetic | Decrease stock again on cancellation | Survived (2 passed) | Killed (1 failed, 96 passed) |

The starter suite killed 1 of 6 mutants (16.7%). The expanded suite killed 6 of 6 (100%). The application file matched the corrected source after each experiment.
