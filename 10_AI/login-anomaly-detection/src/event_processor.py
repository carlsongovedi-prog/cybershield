import csv
from pathlib import Path
from datetime import datetime


# Locate the event dataset
PROJECT_DIR = Path(__file__).resolve().parents[1]
EVENT_FILE = PROJECT_DIR / "data" / "login_events.csv"


def load_login_events():
    """Load individual login events from the CSV file."""

    events = []

    with EVENT_FILE.open(
        mode="r",
        newline="",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:
            events.append(row)

    return events


def normalize_login_event(event):
    """Standardise text values in a login event."""

    normalized = event.copy()

    text_fields = [
        "username",
        "event_type",
        "location",
        "device"
    ]

    for field in text_fields:
        value = normalized.get(field)

        if isinstance(value, str):
            normalized[field] = value.strip().casefold()

    if isinstance(normalized.get("timestamp"), str):
        normalized["timestamp"] = normalized["timestamp"].strip()

    return normalized


def validate_login_event(event):
    """Validate the fields and timestamp of a login event."""

    required_fields = [
        "username",
        "timestamp",
        "event_type",
        "location",
        "device"
    ]

    for field in required_fields:
        if not event.get(field):
            return False

    try:
        datetime.strptime(
            event["timestamp"],
            "%Y-%m-%dT%H:%M:%S"
        )

    except ValueError:
        return False

    if event["event_type"] not in ["success", "failed"]:
        return False

    return True


if __name__ == "__main__":

    events = load_login_events()

    valid_events = 0
    invalid_events = 0

    print("CyberShield Login Event Processor")
    print("=================================")

    for raw_event in events:

        event = normalize_login_event(raw_event)

        if validate_login_event(event):
            valid_events += 1
        else:
            invalid_events += 1

    print(f"Total events: {len(events)}")
    print(f"Valid events: {valid_events}")
    print(f"Invalid events: {invalid_events}")
