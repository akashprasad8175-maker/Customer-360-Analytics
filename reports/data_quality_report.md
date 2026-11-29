# Customer 360 Analytics – Data Quality Report

## Dataset Overview
- Total cleaned transactions: 524,878
- Total columns: 9
- Total revenue: £10,642,110.80
- Analysis period: 1 December 2010 – 9 December 2011

## Data Quality Results
- Duplicate records: 0
- Invalid quantity records: 0
- Invalid unit price records: 0
- Missing CustomerID records: 132,186
- Missing CustomerID percentage: 25.18%

## Business Decisions
1. Exact duplicate records were removed during cleaning.
2. Cancelled transactions, returns and invalid-price records were separated from completed sales.
3. Transactions with missing CustomerID were retained for overall revenue analysis.
4. Missing CustomerID records will be excluded from customer-level analysis where customer identity is required.

## Conclusion
The cleaned dataset is ready for sales performance analysis. Customer-level analysis will account for missing customer identifiers to avoid misleading results.

## Special Investigation – High-Volume Transaction

- Invoice: 581483
- Customer ID: 16446
- Product: PAPER CRAFT, LITTLE BIRDIE
- Quantity: 80,995 units
- Unit price: £2.08
- Revenue: £168,469.60
- Country: United Kingdom
- Date: 9 December 2011

### Finding
The transaction represents an unusually large purchase from a single customer on a single invoice. The revenue calculation is mathematically correct.

### Business Decision
Retain this transaction in the cleaned dataset pending further verification. Flag it for investigation as a potential wholesale or bulk order. Do not classify it as an error without supporting evidence.