# Atomic requirements

Source: Bookstore project instructions, section 4. These statements are the test oracle. The current Python files are not the specification.

Identifiers follow the project plan: R-P1..R-P6 for pricing and R-O1..R-O8 for inventory and order lifecycle. The later defect records use these same identifiers: the premium threshold is R-P2, the exact-stock order rule is R-O1, and cancellation of a non-placed order is R-O3 together with R-O4.

## Scope and assumptions

Monetary amounts are integer cents. Premium, coupon, and express are Boolean flags. Order IDs and SKUs are strings, and tests use them as strings. Initial stock quantities are nonnegative integers.

A string or any other non-integer value supplied where an integer is required is outside the required scope. This applies to quantity, unit price, and subtotal. Those cases are not given requirement identifiers and are not tested.

The line subtotal of an order is quantity times unit price, in cents. Discount and shipping rules below apply to that subtotal.

## Pricing

### R-P1. Subtotal validity

A negative subtotal raises ValueError. Zero is a valid subtotal and is priced by the normal discount and shipping rules.

### R-P2. Premium discount rate

A premium customer receives 15% when the subtotal is at least 10,000 cents. Otherwise a premium customer receives 10%.

### R-P3. Non-premium discount rate

A customer who is not premium receives 5% when a coupon is used, and 0% when no coupon is used.

### R-P4. Discounts do not stack

The premium rate and the coupon rate are not added together. For a premium customer, the coupon does not change the rate required by R-P2.

### R-P5. Shipping fee

Shipping is free when the subtotal is at least 15,000 cents. Below that threshold, premium shipping costs 500 cents, non-premium express shipping costs 1,500 cents, and any other shipment costs 1,000 cents.

### R-P6. Order total

The order total equals the subtotal, minus the discount amount, plus shipping. The discount amount is rounded down to a whole number of cents. Whether shipping is free depends on the original subtotal, not on the discounted amount.

## Inventory and order lifecycle

### R-O1. An order that can be placed

A new order requires all of the following: a unique order ID, a SKU that exists in stock, a quantity greater than zero, a unit price greater than zero, and sufficient stock. A quantity equal to the stock on hand is sufficient and is permitted.

### R-O2. An order that must be rejected

An order that breaks R-O1 raises ValueError. The stock and the stored orders remain unchanged. A repeated order ID does not replace the order already stored under that ID.

### R-O3. Which orders can be cancelled

Only an order in PLACED status can be cancelled. Cancelling an order that is SHIPPED or CANCELLED raises ValueError and leaves both the status and the stock unchanged.

### R-O4. What a valid cancellation does

Cancelling a PLACED order changes its status to CANCELLED and returns the reserved quantity to stock once. Cancelling that same order again does not return the quantity a second time.

### R-O5. What a successful order does

A successful order reduces the stock of its SKU by the ordered quantity, stores the calculated total, and records the status PLACED. The calculated total is the R-P6 total of the line subtotal.

### R-O6. What shipping a placed order does

Only an order in PLACED status can be shipped. Shipping changes the status to SHIPPED and does not change the stock.

### R-O7. Terminal states

SHIPPED and CANCELLED are terminal. Shipping or cancelling an order that is already in either state raises ValueError and does not change the status or the stock.

### R-O8. Unknown order ID

Shipping an unknown order ID raises KeyError. Cancelling an unknown order ID raises KeyError.

## Where the later tests will live

No test in this task implements the requirements above. The traceability table is empty on purpose.

When the partitions, decision tables, and state table are finished, the new tests will be added under tests/ in new files. tests/test_starter.py will stay as supplied. That keeps the starter suite and the extended suite runnable on their own.
