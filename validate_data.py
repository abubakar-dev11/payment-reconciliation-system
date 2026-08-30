import pandas as pd


# =========================
# LOAD DATA
# =========================

INVOICE_FILE = "data/invoices.csv"
PAYMENT_FILE = "data/payments.csv"

invoices = pd.read_csv(INVOICE_FILE)
payments = pd.read_csv(PAYMENT_FILE)


print("\n==============================")
print("DATA VALIDATION")
print("==============================")

print(f"Invoices loaded: {len(invoices):,}")
print(f"Payments loaded: {len(payments):,}")


# =========================
# INVOICE VALIDATION
# =========================

print("\n========== INVOICE CHECKS ==========")

print("Missing invoice IDs:",
    invoices["invoice_id"].isna().sum())

print("Duplicate invoice IDs:",
    invoices["invoice_id"].duplicated().sum())

print("Missing customers:",
    invoices["customer"].isna().sum())

print("Missing invoice amounts:",
    invoices["invoice_amount"].isna().sum())

print("Invalid invoice amounts:",
    (invoices["invoice_amount"] <= 0).sum())

print("Missing invoice dates:",
    invoices["invoice_date"].isna().sum())


# =========================
# PAYMENT VALIDATION
# =========================

print("\n========== PAYMENT CHECKS ==========")

print("Missing payment IDs:",
    payments["payment_id"].isna().sum())

print("Duplicate payment IDs:",
    payments["payment_id"].duplicated().sum())

print("Missing payment amounts:",
    payments["payment_amount"].isna().sum())

print("Invalid payment amounts:",
    (payments["payment_amount"] <= 0).sum())

print("Missing payment dates:",
    payments["payment_date"].isna().sum())


# =========================
# CHECK UNMATCHED INVOICES
# =========================

print("\n========== REFERENCE CHECK ==========")

valid_invoice_ids = set(
    invoices["invoice_id"])

unmatched_payments = payments[
    ~payments["invoice_id"].isin(
        valid_invoice_ids
    )
]

print("Payments with unknown invoice IDs:",
    len(unmatched_payments))


# =========================
# SUMMARY
# =========================

print("\n==============================")
print("DATA VALIDATION COMPLETED")
print("==============================")