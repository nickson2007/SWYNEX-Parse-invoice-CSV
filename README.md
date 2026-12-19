
# SWYNEX – Invoice CSV Parser

## Internship
Python Developer Internship – SWYNEX Technologies

## Project Overview
This project is developed as part of Task 1 of the SWYNEX Python Developer Internship.

The application reads invoice records from a CSV file, converts input values into appropriate Python data types, validates invoice information, and separates valid and rejected records.

## Technologies Used
- Python
- CSV Module
- Decimal Module
- Logging
- Unittest

## Features
- CSV invoice parsing
- Explicit data type conversion
- Invoice field validation
- Invalid record detection
- Error logging
- Separate output for valid and rejected records
- Automated unit testing

## Input Fields
- invoice_id
- date
- customer_code
- quantity
- unit_price
- tax_rate

## Validation Rules
1. Invoice ID must not be empty.
2. Customer code must not be empty.
3. Quantity must be greater than zero.
4. Unit price cannot be negative.
5. Tax rate must be between 0 and 100.
6. Date must follow ISO format.

## Output
- output/parsed_invoices.csv
- logs/malformed_rows.csv
- logs/parser.log

## Testing
Run the following command:

python -m unittest discover -s tests -v

Four unit tests have passed:
- Valid invoice
- Negative quantity
- Invalid date
- Invalid tax rate

## Limitations
- This is a simulated invoice processing project.
- It does not connect to a real accounting system.
- Validation rules are based on documented project assumptions.
- Currency and tax calculations are not performed.

## Developer
Antony Nickson .B
B.E. Computer Science and Design
PERI Institute of Technology
