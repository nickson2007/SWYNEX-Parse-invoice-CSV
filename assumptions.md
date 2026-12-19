
# Assumptions and Decisions

## Assumptions
1. Input data is provided as a CSV file.
2. Invoice dates use YYYY-MM-DD format.
3. Quantity must be a positive integer.
4. Unit price must be a non-negative decimal.
5. Tax rate is represented as a percentage from 0 to 100.
6. Invoice and customer identifiers are treated as strings.

## Technical Decisions
1. Python csv module is used for CSV processing.
2. Decimal is used for financial values to avoid floating-point precision issues.
3. Invalid records are separated from valid records.
4. Python logging is used to record processing errors.
5. Unittest is used for automated validation.

## Limitations
1. Duplicate invoice detection is not implemented.
2. Currency conversion is not supported.
3. No database integration is included.
4. No real accounting system is connected.