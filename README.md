# 💰 Payment Reconciliation System

An automated Python-based payment reconciliation system that compares invoices with payment records, identifies financial exceptions, generates business reports, and provides a Streamlit dashboard for monitoring.

## 🎯 Overview

The system automates invoice and payment reconciliation for finance teams.

It identifies:

- ✅ Matched payments
- ⚠️ Missing payments
- ⚠️ Amount mismatches
- ⚠️ Duplicate payments
- ⚠️ Unknown invoices
- ⚠️ Invalid payments
- 🚨 High-value exceptions

## ✨ Key Features

### 🧠 Smart Input Validation

The system accepts common business file formats:

- `.csv`
- `.xlsx`
- `.xls`

Invoice and payment files can use different formats.

Example:

    input/
    ├── invoices.xlsx
    └── payments.csv

Supported column-name variations are automatically detected and converted into standardized fields.

### 📊 Data Validation

Before reconciliation, the system checks for:

- Missing IDs
- Duplicate IDs
- Missing customers
- Invalid amounts
- Missing dates
- Unknown invoice references

### 🔍 Reconciliation Engine

Invoices and payments are matched using `invoice_id`.

The system compares invoice and payment amounts and assigns a reconciliation status.

### 🚨 Exception Management

Separate reports are generated for:

- Missing Payments
- Amount Mismatches
- Duplicate Payments
- Unknown Invoices
- Invalid Payments

### 💰 Business Reporting

The system generates business metrics including:

- Total records
- Matched records
- Total exceptions
- Exception rate
- Exception breakdown
- Financial impact

### 🚨 High-Value Exceptions

Exceptions above a configurable financial threshold can be identified for priority investigation.

**Current threshold: ₦100,000**

### 📧 Email Alert

The system checks for high-value exceptions and can trigger an email notification when significant financial exceptions are detected.

### 📈 Streamlit Dashboard

An interactive dashboard provides:

- Reconciliation KPIs
- Exception breakdown
- Financial impact
- High-value exceptions
- Investigation insights

## 🔄 Workflow

    Invoice & Payment Files
              ↓
    Smart Input Validation
              ↓
    Data Validation
              ↓
    Reconciliation Engine
              ↓
    Exception Detection
              ↓
    Business Reporting
              ↓
    High-Value Detection
              ↓
    Email Alert
              ↓
    Final Report
              ↓
    Streamlit Dashboard

## 📁 Project Structure

    Project_2/
    │
    ├── input/
    │   ├── invoices.csv
    │   └── payments.csv
    │
    ├── data/
    │   ├── invoices.csv
    │   ├── payments.csv
    │   ├── reconciliation_results.csv
    │   ├── exceptions.csv
    │   ├── missing_payments.csv
    │   ├── amount_mismatches.csv
    │   ├── duplicate_payments.csv
    │   ├── unknown_invoices.csv
    │   ├── invalid_payments.csv
    │   ├── business_summary.csv
    │   ├── high_value_exceptions.csv
    │   └── final_reconciliation_report.csv
    │
    ├── logs/
    │   └── project_2.log
    │
    ├── input_validation.py
    ├── validate_data.py
    ├── reconciliation_engine.py
    ├── exception_reports.py
    ├── business_report.py
    ├── high_value_exceptions.py
    ├── email_alert.py
    ├── final_report.py
    ├── reconcilliation_dashbord.py
    ├── run_project.py
    ├── generate_data.py
    └── README.md

## 📊 Example Results

The system was tested with **5,718 reconciliation records**.

| Metric | Result |
|---|---:|
| Total Records | 5,718 |
| Matched | 3,508 |
| Exceptions | 2,210 |
| Exception Rate | 38.65% |
| Financial Impact | ₦736,119.51 |

### Exception Breakdown

| Exception Type | Count |
|---|---:|
| Duplicate Payments | 768 |
| Missing Payments | 713 |
| Unknown Invoices | 334 |
| Amount Mismatches | 331 |
| Invalid Payments | 64 |

## ▶️ How to Run

### 1. Activate Virtual Environment

Windows:

    .venv\Scripts\activate

### 2. Add Client Files

Place the invoice and payment files inside:

    input/

Supported formats:

    .csv
    .xlsx
    .xls

Example:

    input/
    ├── invoices.xlsx
    └── payments.csv

### 3. Run the Complete Pipeline

    python run_project.py

The pipeline automatically executes all reconciliation processes.

### 4. Launch Dashboard

    streamlit run reconcilliation_dashbord.py

## 🛠️ Technologies

- Python
- Pandas
- Streamlit
- Plotly
- OpenPyXL
- CSV / Excel
- Python Logging

## 📋 Generated Reports

The system automatically generates:

- `reconciliation_results.csv`
- `exceptions.csv`
- `missing_payments.csv`
- `amount_mismatches.csv`
- `duplicate_payments.csv`
- `unknown_invoices.csv`
- `invalid_payments.csv`
- `business_summary.csv`
- `high_value_exceptions.csv`
- `final_reconciliation_report.csv`

## ✅ Project Status

**Project 2 — Payment Reconciliation System**

**Status: Completed ✅**

The system successfully automates:

    Input
      ↓
    Validation
      ↓
    Reconciliation
      ↓
    Exception Detection
      ↓
    Business Analysis
      ↓
    Reporting
      ↓
    Dashboard

Built with Python for automated financial reconciliation and exception monitoring.

## 👨‍💻 Author

**Abubakar Idris Yunusa**