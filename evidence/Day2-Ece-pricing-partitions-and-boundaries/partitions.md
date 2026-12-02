# Pricing partitions and boundaries

Task: Day 2, Ece. Derive equivalence partitions and boundaries for the pricing inputs.
Oracle: section 4 of the instructions and requirements R-P1..R-P6. The current functions are not the oracle.

String or other non-integer values for a subtotal are outside the required scope, so they are not partitions and they are not tested. Premium, coupon, and express are Boolean.

## Subtotal

| Value | Partition | Valid | Why this point is included |
|---|---|---|---|
| −1 | negative | no | The value just below zero. R-P1 requires ValueError. |
| 0 | zero | yes | Zero is a valid subtotal. It is also the boundary between invalid and valid. |
| 9,999 | below 10,000 | yes | The value just below the premium 15% threshold. |
| 10,000 | at the premium threshold | yes | R-P2 says at least 10,000 cents, so the threshold itself takes 15% for a premium customer. |
| 10,001 | just above 10,000 | yes | First value of the 15% band. Shipping is still charged because 10,001 is below 15,000. |
| 14,999 | top of the paid-shipping band | yes | The value just below free shipping. A premium customer still pays 500. |
| 15,000 | at the free-shipping threshold | yes | R-P5 says at least 15,000 cents, so the threshold itself has free shipping. |
| 15,001 | above 15,000 | yes | The value just above free shipping. |

## Flags

| Input | Partitions | Valid |
|---|---|---|
| premium | true, false | both |
| coupon | true, false | both |
| express | true, false | both |

## Examples the tests use

Invalid example, every pricing function: subtotal −1 with flags false, and again with every flag true. Expected result: ValueError. The flags are irrelevant once the subtotal is negative.

Valid examples at the eight subtotal points, with the flag pair that changes the result:

| Subtotal | Premium case | Non-premium case |
|---|---|---|
| 0 | rate 10, shipping 500 | coupon rate 5 and shipping 1,500; no coupon rate 0 and shipping 1,000 |
| 9,999 | rate 10, shipping 500 | coupon rate 5; express shipping 1,500; otherwise shipping 1,000 |
| 10,000 | rate 15, shipping 500, total 9,000 | coupon rate 5; no coupon rate 0 |
| 10,001 | rate 15, discount 1,500, shipping 500, total 9,001 | coupon does not raise the premium rate |
| 14,999 | rate 15, discount 2,249, shipping 500, total 13,250 | express does not replace the premium shipping fee |
| 15,000 | rate 15, discounted amount 12,750, shipping 0, total 12,750 | shipping is 0 for express and for standard as well |
| 15,001 | rate 15, shipping 0, total 12,751 | express shipping is still 0 |

The 10,001 and 14,999 and 15,001 totals are the rounding checks. 10,001 × 15% is 1,500.15 and the discount is 1,500. 14,999 × 15% is 2,249.85 and the discount is 2,249. 15,001 × 15% is 2,250.15 and the discount is 2,250.
