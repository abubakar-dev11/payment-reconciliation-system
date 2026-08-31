import os
import re
import pandas as pd
import logging


# =========================
# LOGGING
# =========================

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/project_2.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# =========================
# CONFIGURATION
# =========================

INPUT_FOLDER = "input"
OUTPUT_FOLDER = "data"

OUTPUT_INVOICE_FILE = os.path.join(
    OUTPUT_FOLDER,
    "invoices.csv"
)

OUTPUT_PAYMENT_FILE = os.path.join(
    OUTPUT_FOLDER,
    "payments.csv"
)


# =========================
# INVOICE HEADER ALIASES
# =========================

INVOICE_HEADER_ALIASES = {

    "invoice_id": [
        "invoice_id",
        "invoice id",
        "invoice number",
        "invoice no",
        "invoice #",
        "invoice_num",
        "invoice_no",
        "invoice reference",
        "invoice ref",
        "bill number",
        "bill no",
        "bill id"
    ],

    "customer": [
        "customer",
        "customer name",
        "customer id",
        "customer_id",
        "client",
        "client name",
        "buyer",
        "buyer name",
        "account name",
        "company",
        "company name"
    ],

    "invoice_amount": [
        "invoice_amount",
        "invoice amount",
        "amount_invoice",
        "amount invoice",
        "invoice total",
        "invoice_total",
        "total invoice",
        "total amount",
        "amount",
        "value",
        "invoice value"
    ],

    "invoice_date": [
        "invoice_date",
        "invoice date",
        "issue date",
        "issued date",
        "bill date",
        "billing date",
        "document date",
        "created date",
        "date"
    ]
}


# =========================
# PAYMENT HEADER ALIASES
# =========================

PAYMENT_HEADER_ALIASES = {

    "payment_id": [
        "payment_id",
        "payment id",
        "payment number",
        "payment no",
        "payment #",
        "payment_num",
        "payment_no",
        "transaction id",
        "transaction number",
        "transaction no",
        "transaction_id",
        "transaction reference",
        "transaction ref",
        "receipt number",
        "receipt no",
        "receipt id"
    ],

    "invoice_id": [
        "invoice_id",
        "invoice id",
        "invoice number",
        "invoice no",
        "invoice #",
        "invoice_num",
        "invoice_no",
        "invoice reference",
        "invoice ref",
        "bill number",
        "bill no",
        "bill id"
    ],

    "payment_amount": [
        "payment_amount",
        "payment amount",
        "amount_payment",
        "amount payment",
        "paid amount",
        "amount paid",
        "payment total",
        "total payment",
        "total paid",
        "amount",
        "value",
        "transaction amount"
    ],

    "payment_date": [
        "payment_date",
        "payment date",
        "paid date",
        "date paid",
        "transaction date",
        "transaction_date",
        "receipt date",
        "received date",
        "date"
    ]
}


# =========================
# NORMALIZE HEADER
# =========================

def normalize_header(header):

    header = str(header).strip().lower()

    header = header.replace("_", " ")
    header = header.replace("-", " ")

    header = re.sub(
        r"\s+",
        " ",
        header
    )

    return header


# =========================
# FIND HEADER
# =========================

def find_header(columns, aliases, used_columns):

    normalized_columns = {
        column: normalize_header(column)
        for column in columns
    }

    normalized_aliases = [
        normalize_header(alias)
        for alias in aliases
    ]

    # Exact match
    for column, normalized in normalized_columns.items():

        if column in used_columns:
            continue

        if normalized in normalized_aliases:
            return column

    # Partial match
    for column, normalized in normalized_columns.items():

        if column in used_columns:
            continue

        for alias in normalized_aliases:

            if (
                alias in normalized
                or normalized in alias
            ):
                return column

    return None


# =========================
# DETECT HEADERS
# =========================

def detect_headers(df, header_aliases, file_type):

    mapping = {}
    used_columns = set()

    for standard_name, aliases in header_aliases.items():

        matched_column = find_header(
            df.columns,
            aliases,
            used_columns
        )

        if matched_column is None:

            logger.error(
                f"{file_type}: Could not detect "
                f"{standard_name}"
            )

            return None

        mapping[matched_column] = standard_name
        used_columns.add(matched_column)

    return mapping


# =========================
# FIND INPUT FILE
# =========================

def find_input_file(file_type):

    possible_names = [
        file_type,
        f"{file_type}s"
    ]

    supported_extensions = [
        ".csv",
        ".xlsx",
        ".xls"
    ]

    for filename in os.listdir(INPUT_FOLDER):

        name, extension = os.path.splitext(filename)

        if extension.lower() not in supported_extensions:
            continue

        normalized_name = name.lower().strip()

        for possible_name in possible_names:

            if normalized_name == possible_name:

                return os.path.join(
                    INPUT_FOLDER,
                    filename
                )

    return None


# =========================
# LOAD INPUT FILE
# =========================

def load_input_file(file_path):

    extension = os.path.splitext(
        file_path
    )[1].lower()

    try:

        if extension == ".csv":

            return pd.read_csv(file_path)

        elif extension in [".xlsx", ".xls"]:

            return pd.read_excel(file_path)

        else:

            logger.error(
                f"Unsupported file format: {extension}"
            )

            return None

    except Exception as error:

        logger.error(
            f"Failed to load {file_path}: {error}"
        )

        return None


# =========================
# PROCESS INVOICE
# =========================

def process_invoice():

    invoice_file = find_input_file("invoice")

    if invoice_file is None:

        print("❌ Invoice file not found.")

        logger.error(
            "Invoice file not found in input folder."
        )

        return False

    print(
        f"\nInvoice file detected: "
        f"{os.path.basename(invoice_file)}"
    )

    invoices = load_input_file(invoice_file)

    if invoices is None:

        print("❌ Could not load invoice file.")

        return False

    if invoices.empty:

        print("❌ Invoice file is empty.")

        logger.error("Invoice file is empty.")

        return False

    print("\nInvoices file:")

    mapping = detect_headers(
        invoices,
        INVOICE_HEADER_ALIASES,
        "Invoice"
    )

    if mapping is None:

        print(
            "❌ Could not detect all invoice columns."
        )

        return False

    for original, standard in mapping.items():

        print(
            f"✅ {original} → {standard}"
        )

    invoices = invoices.rename(
        columns=mapping
    )

    os.makedirs(
        OUTPUT_FOLDER,
        exist_ok=True
    )

    invoices.to_csv(
        OUTPUT_INVOICE_FILE,
        index=False
    )

    print(
        "✅ Invoice standardized successfully."
    )

    print(
        f"Records: {len(invoices):,}"
    )

    print(
        f"Saved to: {OUTPUT_INVOICE_FILE}"
    )

    return True


# =========================
# PROCESS PAYMENT
# =========================

def process_payment():

    payment_file = find_input_file("payment")

    if payment_file is None:

        print("❌ Payment file not found.")

        logger.error(
            "Payment file not found in input folder."
        )

        return False

    print(
        f"\nPayment file detected: "
        f"{os.path.basename(payment_file)}"
    )

    payments = load_input_file(payment_file)

    if payments is None:

        print("❌ Could not load payment file.")

        return False

    if payments.empty:

        print("❌ Payment file is empty.")

        logger.error("Payment file is empty.")

        return False

    print("\nPayments file:")

    mapping = detect_headers(
        payments,
        PAYMENT_HEADER_ALIASES,
        "Payment"
    )

    if mapping is None:

        print(
            "❌ Could not detect all payment columns."
        )

        return False

    for original, standard in mapping.items():

        print(
            f"✅ {original} → {standard}"
        )

    payments = payments.rename(
        columns=mapping
    )

    os.makedirs(
        OUTPUT_FOLDER,
        exist_ok=True
    )

    payments.to_csv(
        OUTPUT_PAYMENT_FILE,
        index=False
    )

    print(
        "✅ Payment standardized successfully."
    )

    print(
        f"Records: {len(payments):,}"
    )

    print(
        f"Saved to: {OUTPUT_PAYMENT_FILE}"
    )

    return True


# =========================
# MAIN VALIDATION
# =========================

def validate_input_files():

    print("\n==============================")
    print("SMART INPUT VALIDATION")
    print("==============================")

    if not os.path.exists(INPUT_FOLDER):

        print("❌ Input folder not found.")

        logger.error(
            "Input folder not found."
        )

        return False

    print("\nFILES INSIDE INPUT FOLDER:")

    print(
        os.listdir(INPUT_FOLDER)
    )

    invoice_result = process_invoice()

    if not invoice_result:

        return False

    payment_result = process_payment()

    if not payment_result:

        return False

    print("\n==============================")
    print("✅ INPUT FILES VALIDATED")
    print("AND STANDARDIZED")
    print("==============================")

    logger.info(
        "Input files validated and standardized successfully"
    )

    return True


# =========================
# RUN
# =========================

if __name__ == "__main__":

    result = validate_input_files()

    if result:

        print("\n==============================")
        print("✅ INPUT VALIDATION PASSED")
        print("==============================")

    else:

        print("\n==============================")
        print("❌ INPUT VALIDATION FAILED")
        print("==============================")

        raise SystemExit(1)