import pandas as pd


# =========================
# CONFIGURATION
# =========================

RECONCILIATION_FILE = (
    "data/reconciliation_results.csv"
)

SUMMARY_FILE = (
    "data/business_summary.csv"
)

HIGH_VALUE_FILE = (
    "data/high_value_exceptions.csv"
)

OUTPUT_FILE = (
    "data/final_reconciliation_report.csv"
)


# =========================
# LOAD FILES
# =========================

reconciliation_df = pd.read_csv(
    RECONCILIATION_FILE
)

summary_df = pd.read_csv(
    SUMMARY_FILE
)

high_value_df = pd.read_csv(
    HIGH_VALUE_FILE
)


print("\n==============================")
print("FINAL CLIENT REPORT")
print("==============================")


# =========================
# RECONCILIATION DETAILS
# =========================

final_df = reconciliation_df.copy()


# =========================
# ADD HIGH-VALUE FLAG
# =========================

if "difference" in final_df.columns:

    final_df["High Value"] = (
        final_df["difference"]
        .abs()
        >= 100000
    )

else:

    final_df["High Value"] = False


# =========================
# SAVE FINAL REPORT
# =========================

final_df.to_csv(
    OUTPUT_FILE,
    index=False
)


# =========================
# DISPLAY SUMMARY
# =========================

summary = dict(
    zip(
        summary_df["Metric"],
        summary_df["Value"]
    )
)


print(
    f"Total Records: "
    f"{int(summary['Total Records']):,}"
)

print(
    f"Matched: "
    f"{int(summary['Matched']):,}"
)

print(
    f"Total Exceptions: "
    f"{int(summary['Total Exceptions']):,}"
)

print(
    f"Exception Rate: "
    f"{float(summary['Exception Rate (%)']):.2f}%"
)

print(
    f"Financial Impact: "
    f"₦{float(summary['Mismatch Financial Impact']):,.0f}"
)

print(
    f"High-Value Cases: "
    f"{len(high_value_df):,}"
)


# =========================
# COMPLETION
# =========================

print(
    "\nFinal client report generated successfully!"
)

print(
    f"Saved to: {OUTPUT_FILE}"
)

print("\n==============================")
print("FINAL REPORT COMPLETED")
print("==============================")