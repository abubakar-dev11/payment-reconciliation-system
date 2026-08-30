import pandas as pd


# =========================
# CONFIGURATION
# =========================

INPUT_FILE = "data/reconciliation_results.csv"


# =========================
# LOAD RECONCILIATION DATA
# =========================

df = pd.read_csv(INPUT_FILE)

print("\n==============================")
print("EXCEPTION MANAGEMENT")
print("==============================")

print(f"Records loaded: {len(df):,}")


# =========================
# GET EXCEPTIONS
# =========================

exceptions = df[
    df["status"] != "Matched"
].copy()

print(f"Total exceptions: {len(exceptions):,}")


# =========================
# SEPARATE EXCEPTIONS
# =========================

missing_payments = exceptions[
    exceptions["status"] == "Missing Payment"]

amount_mismatches = exceptions[
    exceptions["status"] == "Amount Mismatch"]

duplicate_payments = exceptions[
    exceptions["status"] == "Duplicate Payment"]

unknown_invoices = exceptions[
    exceptions["status"] == "Unknown Invoice"]

invalid_payments = exceptions[
    exceptions["status"] == "Invalid Payment"]


# =========================
# SAVE REPORTS
# =========================

exceptions.to_csv(
    "data/exceptions.csv",
    index=False)

missing_payments.to_csv(
    "data/missing_payments.csv",
    index=False)

amount_mismatches.to_csv(
    "data/amount_mismatches.csv",
    index=False)

duplicate_payments.to_csv(
    "data/duplicate_payments.csv",
    index=False)

unknown_invoices.to_csv(
    "data/unknown_invoices.csv",
    index=False)

invalid_payments.to_csv(
    "data/invalid_payments.csv",
    index=False)


# =========================
# SUMMARY
# =========================

print("\n========== EXCEPTION SUMMARY ==========")

print(exceptions["status"]
    .value_counts())

print("\nReports generated successfully!")

print("\nFiles created:")

print("- data/exceptions.csv")
print("- data/missing_payments.csv")
print("- data/amount_mismatches.csv")
print("- data/duplicate_payments.csv")
print("- data/unknown_invoices.csv")
print("- data/invalid_payments.csv")


print("\n==============================")
print("EXCEPTION MANAGEMENT COMPLETED")
print("==============================")