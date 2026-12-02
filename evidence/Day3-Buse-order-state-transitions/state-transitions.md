# Order state transitions

Source: Section 4 of the project instructions and shared requirements R-O3, R-O4, R-O6, R-O7, and R-O8.

Use a fresh Bookstore for each row. Start with five units of SKU A and place order O1 for two units. To prepare a SHIPPED or CANCELLED order, ship or cancel O1 before testing the event. For the unknown-ID rows, use O2 while keeping O1 in the store. Compare stock and stored orders with their values immediately before the tested event.

| Starting state | Event | Expected state or error | Expected stock | Requirements |
| --- | --- | --- | --- | --- |
| PLACED | Ship O1 | SHIPPED | 3, unchanged | R-O6 |
| PLACED | Cancel O1 | CANCELLED | 5, restored by 2 | R-O3, R-O4 |
| SHIPPED | Ship O1 | ValueError; stays SHIPPED | 3, unchanged | R-O7 |
| SHIPPED | Cancel O1 | ValueError; stays SHIPPED | 3, unchanged | R-O3, R-O7 |
| CANCELLED | Ship O1 | ValueError; stays CANCELLED | 5, unchanged | R-O7 |
| CANCELLED | Cancel O1 | ValueError; stays CANCELLED | 5, unchanged; no second restoration | R-O3, R-O4, R-O7 |
| Unknown ID | Ship O2 | KeyError; orders unchanged | 3, unchanged | R-O8 |
| Unknown ID | Cancel O2 | KeyError; orders unchanged | 3, unchanged | R-O8 |

Every rejected event preserves both the full stock dictionary and the full orders dictionary.
