# Day 8 order mutation rerun

Base commit: 94e7e81. Full suite before mutation: 99 passed in 0.12s. Full suite after restoration: 99 passed in 0.12s.

| Mutant | Starter suite | Expanded suite |
| --- | --- | --- |
| M-O1 | 2 passed in 0.02s | 1 failed, 96 passed in 0.13s |
| M-O2 | 1 failed, 1 passed in 0.05s | 6 failed, 91 passed in 0.14s |
| M-O3 | 2 passed in 0.01s | 2 failed, 95 passed in 0.13s |
| M-O4 | 2 passed in 0.01s | 10 failed, 87 passed in 0.16s |
| M-O5 | 2 passed in 0.01s | 4 failed, 93 passed in 0.14s |
| M-O6 | 2 passed in 0.01s | 1 failed, 96 passed in 0.14s |

Starter score: 1/6 (16.7%). Expanded score: 6/6 (100%). These scores match Day 6. The expanded suite still kills every mutant, so no additional order test is needed for this set.
