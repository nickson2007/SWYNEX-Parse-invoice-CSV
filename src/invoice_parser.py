
import csv
import logging
from pathlib import Path
from datetime import date
from decimal import Decimal, InvalidOperation

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "practice-data.csv"
OUTPUT_DIR = BASE_DIR / "output"
LOG_DIR = BASE_DIR / "logs"

OUTPUT_FILE = OUTPUT_DIR / "parsed_invoices.csv"
ERROR_FILE = LOG_DIR / "malformed_rows.csv"

REQUIRED_FIELDS = [
    "invoice_id",
    "date",
    "customer_code",
    "quantity",
    "unit_price",
    "tax_rate"
]

# Configure logging
OUTPUT_DIR.mkdir(exist_ok=True)
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "parser.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def parse_invoice(row):
    """Convert CSV values into explicit Python data types."""

    invoice_id = row["invoice_id"].strip()
    invoice_date = date.fromisoformat(row["date"].strip())
    customer_code = row["customer_code"].strip()
    quantity = int(row["quantity"])
    unit_price = Decimal(row["unit_price"])
    tax_rate = Decimal(row["tax_rate"])

    # Validation rules
    if not invoice_id:
        raise ValueError("Invoice ID cannot be empty")

    if not customer_code:
        raise ValueError("Customer code cannot be empty")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero")

    if unit_price < 0:
        raise ValueError("Unit price cannot be negative")

    if not Decimal("0") <= tax_rate <= Decimal("100"):
        raise ValueError("Tax rate must be between 0 and 100")

    return {
        "invoice_id": invoice_id,
        "date": invoice_date.isoformat(),
        "customer_code": customer_code,
        "quantity": quantity,
        "unit_price": str(unit_price),
        "tax_rate": str(tax_rate)
    }

def process_invoices():
    valid_records = []
    rejected_records = []

    if not INPUT_FILE.exists():
        logging.error("Input file not found: %s", INPUT_FILE)
        print("ERROR: Practice CSV file not found.")
        return

    try:
        with open(INPUT_FILE, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames != REQUIRED_FIELDS:
                raise ValueError("CSV columns do not match required fields")

            for row in reader:
                row_number = reader.line_num

                try:
                    if None in row or any(
                        value is None for value in row.values()
                    ):
                        raise ValueError("Malformed CSV row")

                    invoice = parse_invoice(row)
                    valid_records.append(invoice)

                except (ValueError, InvalidOperation, KeyError) as error:
                    rejected_records.append({
                        "row_number": row_number,
                        "reason": str(error),
                        "row_data": str(row)
                    })
                    logging.warning(
                        "Rejected row %s: %s", row_number, error
                    )

        # Save valid invoices
        with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=REQUIRED_FIELDS)
            writer.writeheader()
            writer.writerows(valid_records)

        # Save rejected rows
        with open(ERROR_FILE, "w", newline="", encoding="utf-8") as file:
            fields = ["row_number", "reason", "row_data"]
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rejected_records)

        logging.info(
            "Processing completed. Valid: %s, Rejected: %s",
            len(valid_records),
            len(rejected_records)
        )

        print("\nINVOICE PROCESSING SUMMARY")
        print("--------------------------")
        print("Total valid invoices:", len(valid_records))
        print("Rejected invoices:", len(rejected_records))
        print("Output:", OUTPUT_FILE)
        print("Error log:", ERROR_FILE)

    except (OSError, csv.Error, ValueError) as error:
        logging.error("Processing failed: %s", error)
        print("Processing failed:", error)

if __name__ == "__main__":
    process_invoices()