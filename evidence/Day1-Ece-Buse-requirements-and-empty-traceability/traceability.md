# Traceability table

Pricing rows were filled when tests/test_pricing.py was added. Order rows stay empty until those tests exist. Expected results come from the requirements, not from the current function output.

| Requirement | Test name | Expected result |
|---|---|---|
| R-P1 | test_negative_subtotal_raises | ValueError for discount, shipping, and total |
| R-P1 | test_discount_rate_partitions and test_shipping_fee_partitions at 0 | Zero is valid and uses the normal rates and fees |
| R-P2 | test_discount_rate_partitions premium rows | 15% at 10,000 and above, otherwise 10% |
| R-P3 | test_discount_rate_partitions non-premium rows | 5% with a coupon, otherwise 0% |
| R-P4 | premium-coupon rows of test_discount_rate_partitions | Coupon does not change the premium rate |
| R-P5 | test_shipping_fee_partitions | 0 at 15,000 and above; otherwise 500, 1,500, or 1,000 |
| R-P6 | test_premium_10001_floors_discount_and_total_is_9001 | Discount 1,500 and total 9,001 |
| R-P6 | test_premium_15000_shipping_follows_original_subtotal | Discounted amount 12,750 and shipping 0 |
| R-P2, R-P5 | test_premium_between_10000_and_14999_gets_15_percent_and_pays_500 | 15% and a 500 fee at 10,000, 10,001, and 14,999 |
| R-P6 | test_order_total_at_boundaries | Total equals subtotal minus the floored discount plus shipping |
| R-O1 |  |  |
| R-O2 |  |  |
| R-O3 |  |  |
| R-O4 |  |  |
| R-O5 |  |  |
| R-O6 |  |  |
| R-O7 |  |  |
| R-O8 |  |  |
