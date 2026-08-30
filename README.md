💰 Payment Reconciliation System

An automated Python-based payment reconciliation system designed to compare invoices and payments, detect financial exceptions, generate business reports, and provide a Streamlit dashboard.

🎯 Project Objective

The purpose of this project is to automate the reconciliation process between company invoices and payment records.

The system can identify:

✅ Matched payments
⚠️ Missing payments
⚠️ Amount mismatches
⚠️ Duplicate payments
⚠️ Unknown invoices
⚠️ Invalid payments
🚨 High-value exceptions

It also generates business reports and provides a Streamlit dashboard for easier investigation and monitoring.

🏗️ Project Structure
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
🔄 System Workflow
Input CSV Files
       ↓
Smart Input Validation
       ↓
Header Detection & Standardization
       ↓
Data Validation
       ↓
Reconciliation Engine
       ↓
Exception Detection
       ↓
Exception Reports
       ↓
Business Report
       ↓
High-Value Exception Detection
       ↓
Email Alert Check
       ↓
Final Client Report
       ↓
Streamlit Dashboard
🧠 Smart Input Validation

The system does not depend on one fixed company header format.

Different companies may use different column names. The Smart Input Validation module detects supported variations and converts them into standardized column names.

Invoice examples
Invoice Number → invoice_id
Customer Name  → customer
Amount         → invoice_amount
Date           → invoice_date
Payment examples
Payment Number → payment_id
Invoice Number → invoice_id
Amount         → payment_amount
Date           → payment_date

This makes the system more flexible when working with datasets from different companies.

📊 Data Validation

Before reconciliation, the system validates the input data.

Invoice Checks
Missing invoice IDs
Duplicate invoice IDs
Missing customers
Missing invoice amounts
Invalid invoice amounts
Missing invoice dates
Payment Checks
Missing payment IDs
Duplicate payment IDs
Missing payment amounts
Invalid payment amounts
Missing payment dates
Reference Checks

The system also checks whether payment records reference valid invoice IDs.

🔍 Reconciliation Engine

The reconciliation engine compares invoice records with payment records using the invoice ID.

It calculates the difference between the invoice amount and payment amount and assigns a reconciliation status.

Reconciliation Statuses
Status	Meaning
Matched	Invoice amount equals payment amount
Amount Mismatch	Invoice and payment amounts are different
Missing Payment	Invoice has no corresponding payment
Duplicate Payment	Multiple payments reference the same invoice
Unknown Invoice	Payment references an invoice that does not exist
Invalid Payment	Payment amount is invalid
🚨 Exception Management

All records that are not successfully matched are treated as exceptions.

The system generates separate reports for each exception type:

exceptions.csv
missing_payments.csv
amount_mismatches.csv
duplicate_payments.csv
unknown_invoices.csv
invalid_payments.csv

This allows a finance team to investigate different types of reconciliation problems separately.

💰 Business Report

The business report summarizes the overall reconciliation performance.

It provides:

Total records
Matched records
Total exceptions
Exception rate
Missing payments
Amount mismatches
Duplicate payments
Unknown invoices
Invalid payments
Financial impact of mismatches
📈 Actual Project Results

The completed system was successfully executed using the test dataset.

Overall Results
Metric	Result
Total Records	5,718
Matched	3,508
Total Exceptions	2,210
Exception Rate	38.65%
Financial Impact	₦736,120
Exception Breakdown
Exception Type	Count
Duplicate Payments	768
Missing Payments	713
Unknown Invoices	334
Amount Mismatches	331
Invalid Payments	64

These results demonstrate that the system can process invoice and payment records, reconcile transactions, identify exceptions, calculate financial impact, and generate reports automatically.

🚨 High-Value Exception Detection

The system can identify exceptions above a defined financial threshold.

Current Threshold
₦100,000

The system reports:

Number of high-value exceptions
Total financial difference

High-value cases can be prioritized for further investigation.

📧 Email Alert Automation

The email alert module checks whether high-value exceptions have been detected.

If high-value exceptions exist, the system is designed to trigger an alert.

When no high-value exceptions are detected:

No high-value exceptions detected.
No email alert required.
📈 Streamlit Dashboard

The project includes a Streamlit dashboard for visualizing reconciliation results.

The dashboard displays:

Total Records
Matched Records
Total Exceptions
Exception Rate
Amount Mismatches
Exception Breakdown
Financial Impact
High-Value Exceptions

The dashboard provides a simple interface for reviewing the financial reconciliation results.

▶️ How to Run
1. Activate the Virtual Environment

Windows:

.venv\Scripts\activate
2. Add Input Files

Place the company invoice and payment CSV files inside:

input/

The system expects:

input/
├── invoices.csv
└── payments.csv

The Smart Input Validation module will detect supported variations in the column names and standardize them automatically.

3. Run the Complete Pipeline
python run_project.py

The pipeline automatically executes all project modules.

4. Run the Dashboard
streamlit run reconcilliation_dashbord.py
🛠️ Technologies Used
Python
Pandas
Streamlit
Plotly
CSV
Logging
Subprocess automation
📁 Input Data

The system works with two main datasets.

Invoice Data

The standardized invoice data contains:

Invoice ID
Customer
Invoice Amount
Invoice Date
Payment Data

The standardized payment data contains:

Payment ID
Invoice ID
Payment Amount
Payment Date

The Smart Input Validation module converts supported company-specific column names into these standardized fields.

📋 Generated Outputs

After a successful pipeline run, the system generates:

Reconciliation Results
        ↓
Exception Reports
        ↓
Business Summary
        ↓
High-Value Exception Report
        ↓
Final Client Report
        ↓
Streamlit Dashboard
Main Output Files
data/reconciliation_results.csv
data/exceptions.csv
data/missing_payments.csv
data/amount_mismatches.csv
data/duplicate_payments.csv
data/unknown_invoices.csv
data/invalid_payments.csv
data/business_summary.csv
data/high_value_exceptions.csv
data/final_reconciliation_report.csv
📝 Logging

The project uses Python logging to record pipeline activity.

Log file:

logs/project_2.log

The automated pipeline records successful and failed script executions together with execution information.

⚙️ Automated Pipeline

The run_project.py script executes the entire reconciliation workflow automatically.

Execution order:

input_validation.py
        ↓
validate_data.py
        ↓
reconciliation_engine.py
        ↓
exception_reports.py
        ↓
business_report.py
        ↓
high_value_exceptions.py
        ↓
email_alert.py
        ↓
final_report.py

If a script fails, the pipeline stops and reports the failed script.

A successful execution ends with:

PROJECT 2 COMPLETED
All processes executed successfully.
Process finished with exit code 0
🧪 Testing

The system was tested using:

Different input record sizes
Different supported invoice column names
Different supported payment column names
Missing payments
Amount mismatches
Duplicate payments
Unknown invoice references
Invalid payment amounts

The final test successfully completed the complete pipeline with:

exit code 0
✅ Project Status
Project 2 — Payment Reconciliation System

Status: COMPLETED ✅

The project successfully automates the process of:

Input
  ↓
Validation
  ↓
Standardization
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

The system is designed to make invoice and payment reconciliation faster, more consistent, and easier to investigate.

👨‍💻 Author

Abubakar Idris Yunusa

Python Automation Projects

Project 2 — Payment Reconciliation System

Built with:
- Python
- Pandas
- Streamlit
- Plotly

Location:
Kano, Nigeria