import streamlit as st
import pandas as pd
import plotly.express as px

# =========================
# PAGE CONFIGURATION
# =========================

st.set_page_config(
    page_title="Payment Reconciliation Dashboard",
    page_icon="💰",
    layout="wide")


# =========================
# TITLE
# =========================

st.title("💰 Payment Reconciliation Dashboard")
st.caption("Automated invoice and payment reconciliation system")


# =========================
# LOAD BUSINESS SUMMARY
# =========================

SUMMARY_FILE = "data/business_summary.csv"

summary_df = pd.read_csv(
    SUMMARY_FILE)


# =========================
# DISPLAY SUMMARY
# =========================
summary = dict(
    zip(summary_df["Metric"],
        summary_df["Value"]))


total_records = int(
    summary["Total Records"])

matched = int(
    summary["Matched"])

exceptions = int(
    summary["Total Exceptions"])

exception_rate = float(
    summary["Exception Rate (%)"])

amount_mismatches = int(
    summary["Amount Mismatches"])
# =========================
# KPI CARDS
# =========================

st.subheader("Reconciliation Overview")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "Total Records",
    f"{total_records:,}")

col2.metric(
    "Matched",
    f"{matched:,}")

col3.metric(
    "Exceptions",
    f"{exceptions:,}")

col4.metric(
    "Exception Rate",
    f"{exception_rate:.2f}%")
col5.metric(
    "Amount Mismatches",
    f"{amount_mismatches:,}"
)
# EXCEPTION BREAKDOWN
# =========================

st.subheader("Exception Breakdown")


exception_data = pd.DataFrame({
    "Exception Type": [
        "Missing Payments",
        "Amount Mismatches",
        "Duplicate Payments",
        "Unknown Invoices",
        "Invalid Payments"
    ],
    "Count": [
        int(summary["Missing Payments"]),
        int(summary["Amount Mismatches"]),
        int(summary["Duplicate Payments"]),
        int(summary["Unknown Invoices"]),
        int(summary["Invalid Payments"])
    ]
})


fig = px.bar(
    exception_data,
    x="Exception Type",
    y="Count",
    title="Reconciliation Exceptions"
)


st.plotly_chart(
    fig,
    use_container_width=True)
st.subheader("💰 Financial Impact")

financial_impact = float(
    summary["Mismatch Financial Impact"])

col1, col2 = st.columns(2)

col1.metric(
    "Mismatch Financial Impact",
    f"₦{financial_impact:,.0f}")

col2.metric(
    "Amount Mismatches",
    f"{amount_mismatches:,}")
st.subheader("🚨 High-Value Exceptions")

HIGH_VALUE_FILE = "data/high_value_exceptions.csv"

high_value_df = pd.read_csv(
    HIGH_VALUE_FILE)

high_value_count = len(
    high_value_df)

high_value_amount = (
    high_value_df["difference"]
    .abs()
    .sum())


col1, col2 = st.columns(2)

col1.metric(
    "High-Value Cases",
    f"{high_value_count:,}")

col2.metric(
    "High-Value Difference",
    f"₦{high_value_amount:,.0f}")
st.dataframe(
    high_value_df,
    use_container_width=True)
if high_value_df.empty:
    st.success("✅ No high-value exceptions detected.")
else:
    st.warning(
        f"⚠️ {len(high_value_df):,} "
        "high-value exceptions require investigation.")
# =========================
# FINAL RECONCILIATION REPORT
# =========================

st.subheader("📋 Final Reconciliation Report")

FINAL_REPORT_FILE = "data/final_reconciliation_report.csv"

final_df = pd.read_csv(FINAL_REPORT_FILE)


# =========================
# STATUS FILTER
# =========================

status_options = [
    "All",
    "Matched",
    "Missing Payment",
    "Amount Mismatch",
    "Duplicate Payment",
    "Unknown Invoice",
    "Invalid Payment"
]

selected_status = st.selectbox(
    "Filter by Status",
    status_options
)


# =========================
# SEARCH
# =========================

search = st.text_input(
    "🔎 Search Invoice ID or Customer"
)


# =========================
# APPLY STATUS FILTER
# =========================

filtered_df = final_df.copy()

if selected_status != "All":

    filtered_df = filtered_df[
        filtered_df["status"] == selected_status
    ]


# =========================
# APPLY SEARCH FILTER
# =========================

if search:

    search = search.lower()

    filtered_df = filtered_df[
        filtered_df["invoice_id"]
        .astype(str)
        .str.lower()
        .str.contains(search, na=False)
        |
        filtered_df["customer"]
        .astype(str)
        .str.lower()
        .str.contains(search, na=False)
    ]


# =========================
# DISPLAY RESULTS
# =========================

st.write(
    f"Showing {len(filtered_df):,} "
    f"of {len(final_df):,} records"
)

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)


# =========================
# DOWNLOAD REPORT
# =========================

csv_data = filtered_df.to_csv(
    index=False
)

st.download_button(
    label="⬇️ Download Filtered Report",
    data=csv_data,
    file_name="reconciliation_report.csv",
    mime="text/csv"
)