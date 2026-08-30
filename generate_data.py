import pandas as pd
import random
import os
from datetime import datetime, timedelta


# =========================
# CONFIGURATION
# =========================

OUTPUT_FOLDER = "data"

INVOICE_FILE = os.path.join(
    OUTPUT_FOLDER,
    "invoices.csv"
)

PAYMENT_FILE = os.path.join(
    OUTPUT_FOLDER,
    "payments.csv"
)

TOTAL_RECORDS = 5000


# =========================
# CREATE DATA FOLDER
# =========================

os.makedirs(
    OUTPUT_FOLDER,
    exist_ok=True
)


# =========================
# SAMPLE DATA
# =========================

customers = [
    "ABC Ltd",
    "XYZ Company",
    "Global Traders",
    "Prime Industries",
    "Alpha Services",
    "Beta Logistics",
    "Delta Solutions",
    "Mega Stores",
    "Nova Enterprises",
    "Unity Group"
]


# =========================
# GENERATE INVOICES
# =========================

invoices = []

start_date = datetime(2026, 1, 1)

for i in range(1, TOTAL_RECORDS + 1):

    invoice_id = f"INV{i:05d}"

    customer = random.choice(customers)

    amount = random.randint(
        10_000,
        1_000_000
    )

    invoice_date = (
        start_date
        + timedelta(
            days=random.randint(0, 240)
        )
    )

    invoices.append({
        "invoice_id": invoice_id,
        "customer": customer,
        "invoice_amount": amount,
        "invoice_date": invoice_date
    })


invoices_df = pd.DataFrame(invoices)


# =========================
# GENERATE PAYMENTS
# =========================

payments = []

payment_counter = 1

for _, invoice in invoices_df.iterrows():

    # Randomly decide what happens
    scenario = random.choices(
        [
            "matched",
            "amount_mismatch",
            "missing_payment",
            "duplicate_payment"
        ],
        weights=[
            75,
            10,
            10,
            5
        ]
    )[0]

    if scenario == "missing_payment":
        continue

    payment_amount = invoice["invoice_amount"]

    # Create amount mismatch
    if scenario == "amount_mismatch":

        difference = random.randint(
            1_000,
            50_000
        )

        payment_amount -= difference

    payment_date = (
        invoice["invoice_date"]
        + timedelta(
            days=random.randint(1, 10)
        )
    )

    payments.append({
        "payment_id": f"PAY{payment_counter:05d}",
        "invoice_id": invoice["invoice_id"],
        "payment_amount": payment_amount,
        "payment_date": payment_date
    })

    payment_counter += 1

    # Create duplicate payment
    if scenario == "duplicate_payment":

        duplicate_date = (
            payment_date
            + timedelta(days=1)
        )

        payments.append({
            "payment_id": f"PAY{payment_counter:05d}",
            "invoice_id": invoice["invoice_id"],
            "payment_amount": payment_amount,
            "payment_date": duplicate_date
        })

        payment_counter += 1


# =========================
# ADD MISSING INVOICE CASES
# =========================

for i in range(1, 101):

    payments.append({
        "payment_id": f"PAY{payment_counter:05d}",
        "invoice_id": f"INV999{i:03d}",
        "payment_amount": random.randint(
            10_000,
            500_000
        ),
        "payment_date": (
            start_date
            + timedelta(
                days=random.randint(1, 240)
            )
        )
    })

    payment_counter += 1


payments_df = pd.DataFrame(payments)


# =========================
# SAVE DATA
# =========================

invoices_df.to_csv(
    INVOICE_FILE,
    index=False)

payments_df.to_csv(
    PAYMENT_FILE,
    index=False)


# =========================
# SUMMARY
# =========================

print("\n==============================")
print("DATA GENERATION COMPLETED")
print("==============================")

print(f"Invoices generated: "
      f"{len(invoices_df):,}")

print(
    f"Payments generated: "
    f"{len(payments_df):,}")

print("\nFiles saved:")

print(f"- {INVOICE_FILE}")

print(f"- {PAYMENT_FILE}")