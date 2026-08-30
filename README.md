# 💰 Payment Reconciliation System

An automated Python-based payment reconciliation system that compares invoices with payment records, detects financial exceptions, generates business reports, and provides a Streamlit dashboard for monitoring and investigation.

## 🎯 Overview

The system automates the reconciliation process between company invoices and payment records.

It helps finance teams quickly identify:

- Matched payments
- Missing payments
- Amount mismatches
- Duplicate payments
- Unknown invoices
- Invalid payments
- High-value financial exceptions

The system also calculates the financial impact of exceptions and generates structured reports for further investigation.

## ✨ Key Features

### 🧠 Smart Input Validation

Supports different CSV column naming conventions and automatically standardizes supported headers into a consistent format.

### 📊 Data Validation

Validates invoice and payment data by checking:

- Missing values
- Duplicate IDs
- Invalid amounts
- Missing dates
- Invalid invoice references

### 🔍 Automated Reconciliation

Invoices and payments are matched using the `invoice_id`.

The system compares invoice and payment amounts and assigns a reconciliation status.

### 🚨 Exception Detection

Automatically detects and separates:

- Missing Payments
- Amount Mismatches
- Duplicate Payments
- Unknown Invoices
- Invalid Payments

### 💰 Business Reporting

Generates business summaries containing:

- Total records
- Matched records
- Total exceptions
- Exception rate
- Exception breakdown
- Financial impact

### 🚨 High-Value Exception Detection

Identifies exceptions above a configurable financial threshold.

**Current threshold: ₦100,000**

### 📧 Email Alert Automation

Checks for high-value exceptions and can trigger an email alert when significant exceptions are detected.

### 📈 Streamlit Dashboard

Provides an interactive dashboard for monitoring reconciliation performance, exception breakdowns, financial impact, and high-value exceptions.

### 📝 Logging

Records pipeline activities and execution information using Python logging.

## 🔄 How It Works

The reconciliation workflow is:

    Invoice & Payment CSV Files
              ↓
    Smart Input Validation
              ↓
    Data Validation
              ↓
    Reconciliation Engine
              ↓
    Exception Detection
              ↓
    Business Analysis
              ↓
    High-Value Exception Detection
              ↓
    Email Alert Check
              ↓
    Final Client Report
              ↓
    Streamlit Dashboard

The complete pipeline is automated through:

    python run_project.py

## 📊 Project Results

The system was successfully tested using a dataset containing **5,718 records**.

| Metric | Result |
|---|---:|
| Total Records | 5,718 |
| Matched Records | 3,508 |
| Total Exceptions | 2,210 |
| Exception Rate | 38.65% |
| Financial Impact | ₦736,120 |

### Exception Breakdown

| Exception Type | Count |
|---|---:|
| Duplicate Payments | 768 |
| Missing Payments | 713 |
| Unknown Invoices | 334 |
| Amount Mismatches | 331 |
| Invalid Payments | 64 |

These results demonstrate that the system can process transaction records, reconcile payments, identify financial exceptions, calculate financial impact, and generate reports automatically.

## 📁 Project Structure

    project_2/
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

## 📈 Dashboard

The Streamlit dashboard provides an interface for reviewing reconciliation results.

It displays:

- Total Records
- Matched Records
- Total Exceptions
- Exception Rate
- Exception Breakdown
- Financial Impact
- High-Value Exceptions

Run the dashboard with:

    streamlit run reconcilliation_dashbord.py

## 📤 Generated Reports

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

## ⚙️ Technologies

- Python
- Pandas
- Streamlit
- Plotly
- CSV
- Python Logging
- Subprocess Automation

## ▶️ How to Run

### 1. Activate the Virtual Environment

Windows:

    .venv\Scripts\activate

### 2. Add Input Files

Place the invoice and payment CSV files inside:

    input/
    ├── invoices.csv
    └── payments.csv

The Smart Input Validation module detects supported column variations automatically.

### 3. Run the Complete Pipeline

    python run_project.py

### 4. Run the Dashboard

    streamlit run reconcilliation_dashbord.py

A successful pipeline execution ends with:

    PROJECT 2 COMPLETED
    All processes executed successfully.
    Process finished with exit code 0

## 🧪 Testing

The system was tested with:

- Different input record sizes
- Different supported column names
- Missing payments
- Amount mismatches
- Duplicate payments
- Unknown invoice references
- Invalid payment amounts

The complete pipeline successfully finished with **exit code 0**.

## 📌 Project Status

**Project 2 — Payment Reconciliation System**

**Status: COMPLETED ✅**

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

## 👨‍💻 Author

**Abubakar Idris Yunusa**

Python Automation Projects

**Project 2 — Payment Reconciliation System**

Built with Python, Pandas, Streamlit, and Plotly.

📍 Kano, Nigeria