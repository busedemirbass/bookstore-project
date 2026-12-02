# Discount and shipping decision tables

Task: Day 3, Ece. One complete table and one reduced table for discount, and the same pair for shipping.
Each table uses one threshold and two Boolean flags. A negative subtotal is outside both tables: R-P1 requires ValueError, and the flags are don't-care.

The don't-care symbol is an em dash. A condition is don't-care only where every value of that condition produces the same action. That is the justification for each reduction.

## Discount, complete

Threshold: subtotal is at least 10,000 cents. Flags: premium, coupon. Applies only when the subtotal is zero or positive.

| Rule | ≥ 10,000 | Premium | Coupon | Rate |
|---|---|---|---|---|
| 1 | T | T | T | 15 |
| 2 | T | T | F | 15 |
| 3 | F | T | T | 10 |
| 4 | F | T | F | 10 |
| 5 | T | F | T | 5 |
| 6 | T | F | F | 0 |
| 7 | F | F | T | 5 |
| 8 | F | F | F | 0 |

Negative subtotal, flags don't-care: ValueError.

## Discount, reduced

Coupon is don't-care for a premium customer because R-P4 says the coupon does not stack with the premium rate. The 10,000 threshold is don't-care for a non-premium customer because R-P3 depends only on the coupon.

| ≥ 10,000 | Premium | Coupon | Rate |
|---|---|---|---|
| T | T | — | 15 |
| F | T | — | 10 |
| — | F | T | 5 |
| — | F | F | 0 |

Rules 1 and 2 collapse. Rules 3 and 4 collapse. Rules 5 and 7 collapse. Rules 6 and 8 collapse.

## Shipping, complete

Threshold: subtotal is at least 15,000 cents. Flags: premium, express. Applies only when the subtotal is zero or positive.

| Rule | ≥ 15,000 | Premium | Express | Fee |
|---|---|---|---|---|
| 1 | T | T | T | 0 |
| 2 | T | T | F | 0 |
| 3 | T | F | T | 0 |
| 4 | T | F | F | 0 |
| 5 | F | T | T | 500 |
| 6 | F | T | F | 500 |
| 7 | F | F | T | 1,500 |
| 8 | F | F | F | 1,000 |

Negative subtotal, flags don't-care: ValueError.

## Shipping, reduced

Both flags are don't-care once the subtotal reaches 15,000, because free shipping is decided from the original subtotal alone. Below that threshold, express is don't-care for a premium customer because premium shipping is 500 cents whether or not express is selected.

| ≥ 15,000 | Premium | Express | Fee |
|---|---|---|---|
| T | — | — | 0 |
| F | T | — | 500 |
| F | F | T | 1,500 |
| F | F | F | 1,000 |

Rules 1 through 4 collapse. Rules 5 and 6 collapse. Rules 7 and 8 stay separate.
