import pandas as pd


# =========================
# CONFIGURATION
# =========================

INVOICE_FILE = "data/invoices.csv"
PAYMENT_FILE = "data/payments.csv"

OUTPUT_FILE = "data/reconciliation_results.csv"


# =========================
# LOAD DATA
# =========================

invoices = pd.read_csv(INVOICE_FILE)
payments = pd.read_csv(PAYMENT_FILE)

print("\n==============================")
print("FULL RECONCILIATION ENGINE")
print("==============================")

print(f"Invoices loaded: {len(invoices):,}")
print(f"Payments loaded: {len(payments):,}")


# =========================
# CONVERT AMOUNTS
# =========================

invoices["invoice_amount"] = pd.to_numeric(
    invoices["invoice_amount"],
    errors="coerce"
)

payments["payment_amount"] = pd.to_numeric(
    payments["payment_amount"],
    errors="coerce"
)


# =========================
# CHECK UNKNOWN INVOICES
# =========================

valid_invoice_ids = set(
    invoices["invoice_id"]
)

unknown_payments = payments[
    ~payments["invoice_id"].isin(
        valid_invoice_ids
    )
].copy()

unknown_payments["status"] = "Unknown Invoice"


# =========================
# CHECK DUPLICATE PAYMENTS
# =========================

payments["duplicate_payment"] = (
    payments
    .duplicated(
        subset=["invoice_id"],
        keep=False
    )
)


# =========================
# RECONCILE VALID PAYMENTS
# =========================

valid_payments = payments[
    payments["invoice_id"].isin(
        valid_invoice_ids
    )
].copy()


# =========================
# MATCH INVOICES & PAYMENTS
# =========================

reconciliation = invoices.merge(
    valid_payments,
    on="invoice_id",
    how="left"
)


# =========================
# CALCULATE DIFFERENCE
# =========================

reconciliation["difference"] = (
    reconciliation["invoice_amount"]
    - reconciliation["payment_amount"]
)


# =========================
# DETERMINE STATUS
# =========================

def determine_status(row):

    if pd.isna(row["payment_id"]):
        return "Missing Payment"

    if row["payment_amount"] <= 0:
        return "Invalid Payment"

    if row["duplicate_payment"]:
        return "Duplicate Payment"

    if row["difference"] == 0:
        return "Matched"

    return "Amount Mismatch"


reconciliation["status"] = (
    reconciliation.apply(
        determine_status,
        axis=1
    )
)


# =========================
# PREPARE UNKNOWN PAYMENTS
# =========================

unknown_payments["invoice_amount"] = None
unknown_payments["customer"] = None
unknown_payments["invoice_date"] = None
unknown_payments["difference"] = None


# =========================
# SELECT COMMON COLUMNS
# =========================

result_columns = [
    "invoice_id",
    "customer",
    "invoice_amount",
    "invoice_date",
    "payment_id",
    "payment_amount",
    "payment_date",
    "difference",
    "status"
]

reconciliation = reconciliation[
    result_columns
]

unknown_payments = unknown_payments[
    result_columns
]


# =========================
# COMBINE RESULTS
# =========================

final_results = pd.concat(
    [
        reconciliation,
        unknown_payments
    ],
    ignore_index=True
)


# =========================
# SUMMARY
# =========================

print("\n========== FULL RECONCILIATION SUMMARY ==========")

summary = (
    final_results["status"]
    .value_counts()
)

print(summary)


# =========================
# TOTAL EXCEPTIONS
# =========================

exceptions = final_results[
    final_results["status"] != "Matched"
]

print(
    f"\nTotal exceptions: "
    f"{len(exceptions):,}"
)


# =========================
# SAVE RESULTS
# =========================

final_results.to_csv(
    OUTPUT_FILE,
    index=False
)


print("\n==============================")
print("FULL RECONCILIATION COMPLETED")
print("==============================")

print(
    f"Results saved to: {OUTPUT_FILE}"
)