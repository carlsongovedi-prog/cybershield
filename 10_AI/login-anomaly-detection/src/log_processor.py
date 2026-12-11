
import csv
from pathlib import Path


# Find the CSV file relative to this Python script
PROJECT_DIR = Path(__file__).resolve().parents[1]
DATA_FILE = PROJECT_DIR / "data" / "login_logs.csv"


def load_login_logs():
    """Read login records from the CSV file."""

    login_records = []

    with DATA_FILE.open(mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            login_records.append(row)

    return login_records


def normalize_login_record(record):
    """Standardise login record values before analysis."""

    normalized = record.copy()

    # standardise text fields
    text_fields = [
        "username",
        "location",
        "device",
        "status"
    ]
    for field in text_fields:
        value = normalized.get(field)

        if isinstance(value, str):
            normalized[field] = value.strip().casefold()

    # Remove unnecessary spaces from numeric and time fields
    if isinstance(normalized.get("login_time"), str):
        normalized["login_time"] = normalized["login_time"].strip()

    if isinstance(normalized.get("failed_attempts"), str):
        normalized["failed_attempts"] = normalized["failed_attempts"].strip()

    return normalized


def validate_login_record(record):
    """Check whether a login record has the required fields."""

    required_fields = [
        "username",
        "login_time",
        "failed_attempts",
        "location",
        "device",
        "status"
    ]

    for field in required_fields:
        if not record.get(field):
            return False

    try:
        hour, minute = map(int, record["login_time"].split(":"))

        if not (0 <= hour <= 23 and 0 <= minute <= 59):
            return False

        failed_attempts = int(record["failed_attempts"])

        if failed_attempts < 0:
            return False

    except (ValueError, KeyError):
        return False

    if record["status"] not in ["success", "failed"]:
        return False

    return True


if __name__ == "__main__":

    records = load_login_logs()

    print("CyberShield Login Log Processor")
    print("================================")

    print(f"Total login records: {len(records)}")

    valid_records = 0
    invalid_records = 0

    for record in records:
        if validate_login_record(record):
            valid_records += 1
        else:
            invalid_records += 1

    print(f"Valid records: {valid_records}")
    print(f"Invalid records: {invalid_records}")
