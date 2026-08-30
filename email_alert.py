import pandas as pd
import smtplib
import os
from dotenv import load_dotenv
from email.message import EmailMessage

load_dotenv()
# =========================
# CONFIGURATION
# =========================

HIGH_VALUE_FILE = "data/high_value_exceptions.csv"
SENDER_EMAIL = os.getenv("SENDER_EMAIL")
RECEIVER_EMAIL = os.getenv("RECEIVER_EMAIL")
APP_PASSWORD = os.getenv("APP_PASSWORD")

# =========================
# LOAD HIGH-VALUE EXCEPTIONS
# =========================

high_value_df = pd.read_csv(
    HIGH_VALUE_FILE
)


print("\n==============================")
print("EMAIL ALERT AUTOMATION")
print("==============================")


# =========================
# EMAIL FUNCTION
# =========================

def send_alert():

    high_value_count = len(
        high_value_df
    )

    total_difference = (
        high_value_df["difference"]
        .abs()
        .sum()
    )

    message = EmailMessage()

    message["Subject"] = (
        "🚨 High-Value Reconciliation Alert"
    )

    message["From"] = SENDER_EMAIL

    message["To"] = RECEIVER_EMAIL

    message.set_content(
        f"""
High-Value Reconciliation Alert

High-Value Exceptions: {high_value_count:,}

Total Financial Difference:
₦{total_difference:,.0f}

Please review the affected transactions
in the reconciliation report.

This is an automated alert.
"""
    )

    with smtplib.SMTP_SSL(
        "smtp.gmail.com",
        465
    ) as server:

        server.login(
            SENDER_EMAIL,
            APP_PASSWORD
        )

        server.send_message(message)


# =========================
# CHECK FOR EXCEPTIONS
# =========================

if high_value_df.empty:

    print("No high-value exceptions detected.")

    print("No email alert required.")

else:

    print(f"High-value exceptions: "
        f"{len(high_value_df):,}")

    send_alert()

    print(
        "🚨 Email alert sent successfully!"
    )


print("\n==============================")
print("EMAIL ALERT CHECK COMPLETED")
print("==============================")