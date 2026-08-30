import subprocess
import sys
import logging
import time
import os


# =========================
# LOGGING
# =========================

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/project_2.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# =========================
# PROJECT PIPELINE
# =========================

scripts = [
    "input_validation.py",
    "validate_data.py",
    "reconciliation_engine.py",
    "exception_reports.py",
    "business_report.py",
    "high_value_exceptions.py",
    "email_alert.py",
    "final_report.py"
]


# =========================
# START
# =========================

print("\n==============================")
print("PAYMENT RECONCILIATION SYSTEM")
print("==============================\n")


# =========================
# RUN PIPELINE
# =========================

for script in scripts:

    print("\n------------------------------")
    print(f"Running: {script}")
    print("------------------------------")

    start_time = time.perf_counter()

    logger.info(f"STARTED: {script}")

    # Check if script exists
    if not os.path.exists(script):

        print(f"❌ Script not found: {script}")

        logger.error(
            f"Script not found: {script}"
        )

        print("\n❌ Pipeline stopped.")
        sys.exit(1)

    result = subprocess.run(
        [sys.executable, script]
    )

    elapsed_time = (
        time.perf_counter() - start_time
    )

    if result.returncode != 0:

        logger.error(
            f"FAILED: {script} | "
            f"Time: {elapsed_time:.2f} seconds"
        )

        print("\n❌ Pipeline stopped.")
        print(f"Failed script: {script}")

        sys.exit(1)

    logger.info(f"SUCCESS: {script} | "
        f"Time: {elapsed_time:.2f} seconds")


# =========================
# COMPLETED
# =========================

print("\n==============================")
print("✅ PROJECT 2 COMPLETED")
print("==============================")

print("\nAll processes executed successfully.")

logger.info("Project 2 completed successfully")