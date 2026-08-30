import pandas as pd


# =========================
# CONFIGURATION
# =========================

INPUT_FILE = "data/reconciliation_results.csv"
OUTPUT_FILE = "data/high_value_exceptions.csv"

HIGH_VALUE_THRESHOLD = 100000


# =========================
# LOAD DATA
# =========================

df = pd.read_csv(INPUT_FILE)

print("\n==============================")
print("HIGH-VALUE EXCEPTION DETECTION")
print("==============================")


# =========================
# PREPARE DIFFERENCE
# =========================

df["difference"] = pd.to_numeric(
    df["difference"],
    errors="coerce"
)


# =========================
# FIND HIGH-VALUE EXCEPTIONS
# =========================

high_value = df[
    (
        df["status"] == "Amount Mismatch"
    )
    &
    (
        df["difference"].abs()
        >= HIGH_VALUE_THRESHOLD
    )
].copy()


# =========================
# SORT BY VALUE
# =========================

high_value = high_value.sort_values(
    "difference",
    key=lambda x: x.abs(),
    ascending=False
)


# =========================
# SAVE REPORT
# =========================

high_value.to_csv(
    OUTPUT_FILE,
    index=False)


# =========================
# SUMMARY
# =========================

print(f"Threshold: "
    f"₦{HIGH_VALUE_THRESHOLD:,.0f}")

print(f"High-value exceptions: "
    f"{len(high_value):,}")

print(f"Total financial difference: "
    f"₦{high_value['difference'].abs().sum():,.2f}")

print("\nReport saved successfully!")

print(f"Saved to: {OUTPUT_FILE}")

print("\n==============================")
print("HIGH-VALUE DETECTION COMPLETED")
print("==============================")