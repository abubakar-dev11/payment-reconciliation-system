import pandas as pd


# =========================
# CONFIGURATION
# =========================

INPUT_FILE = "data/reconciliation_results.csv"
OUTPUT_FILE = "data/business_summary.csv"


# =========================
# LOAD DATA
# =========================

df = pd.read_csv(INPUT_FILE)

print("\n==============================")
print("BUSINESS RECONCILIATION REPORT")
print("==============================")


# =========================
# BASIC COUNTS
# =========================

total_records = len(df)

matched = (df["status"] == "Matched").sum()

missing_payment = (
    df["status"] == "Missing Payment").sum()

amount_mismatch = (
    df["status"] == "Amount Mismatch").sum()

duplicate_payment = (
    df["status"] == "Duplicate Payment").sum()

unknown_invoice = (
    df["status"] == "Unknown Invoice").sum()

invalid_payment = (
    df["status"] == "Invalid Payment").sum()


# =========================
# FINANCIAL IMPACT
# =========================

mismatch_df = df[
    df["status"] == "Amount Mismatch"].copy()

mismatch_df["difference"] = pd.to_numeric(
    mismatch_df["difference"],
    errors="coerce")

total_mismatch_value = (
    mismatch_df["difference"]
    .abs()
    .sum())


# =========================
# EXCEPTION RATE
# =========================

total_exceptions = (
    total_records - matched)

exception_rate = (
    total_exceptions
    / total_records) * 100


# =========================
# DISPLAY REPORT
# =========================

print(f"Total Records: {total_records:,}")

print(f"Matched: {matched:,}")

print(f"Total Exceptions: "
    f"{total_exceptions:,}")

print(f"Exception Rate: "
    f"{exception_rate:.2f}%")

print(f"Missing Payments: "
    f"{missing_payment:,}")

print(f"Amount Mismatches: "
    f"{amount_mismatch:,}")

print(f"Duplicate Payments: "
    f"{duplicate_payment:,}")

print(f"Unknown Invoices: "
    f"{unknown_invoice:,}")

print(f"Invalid Payments: "
    f"{invalid_payment:,}")

print(f"Mismatch Financial Impact: "
    f"₦{total_mismatch_value:,.2f}")


# =========================
# CREATE SUMMARY TABLE
# =========================

summary = pd.DataFrame({
    "Metric": [
        "Total Records",
        "Matched",
        "Total Exceptions",
        "Exception Rate (%)",
        "Missing Payments",
        "Amount Mismatches",
        "Duplicate Payments",
        "Unknown Invoices",
        "Invalid Payments",
        "Mismatch Financial Impact"
    ],
    "Value": [
        total_records,
        matched,
        total_exceptions,
        round(exception_rate, 2),
        missing_payment,
        amount_mismatch,
        duplicate_payment,
        unknown_invoice,
        invalid_payment,
        total_mismatch_value
    ]
})


# =========================
# SAVE REPORT
# =========================

summary.to_csv(
    OUTPUT_FILE,
    index=False
)

print("\nBusiness summary saved successfully!")

print(f"Saved to: {OUTPUT_FILE}")

print("\n==============================")
print("BUSINESS REPORT COMPLETED")
print("==============================")