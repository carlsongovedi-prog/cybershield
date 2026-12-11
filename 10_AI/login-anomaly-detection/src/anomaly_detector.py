
from log_processor import load_login_logs, validate_login_record, normalize_login_record
from risk_scoring import calculate_risk_score, classify_risk


def detect_unusual_time(record):
    """Flag logins before 06:00 or after 20:00."""

    hour = int(record["login_time"].split(":")[0])

    if hour < 6 or hour > 20:
        return True

    return False


def detect_multiple_failures(record):
    """Flag records containing five or more failed attempts."""

    failed_attempts = int(record["failed_attempts"])

    if failed_attempts >= 5:
        return True

    return False


def detect_new_location(record, known_locations):
    """Check whether a login location is new for the user."""

    if not known_locations:
        return False

    return record["location"] not in known_locations


def detect_new_device(record, known_devices):
    """Check whether a login device is new for the user."""

    if not known_devices:
        return False

    return record["device"] not in known_devices


def analyse_login(record, known_locations=None, known_devices=None):
    """Detect anomalies and calculate the login risk."""

    alerts = []

    if detect_unusual_time(record):
        alerts.append("Unusual login time")

    if detect_multiple_failures(record):
        alerts.append("Multiple failed attempts")

    if known_locations is not None:
        if detect_new_location(record, known_locations):
            alerts.append("New location")

    if known_devices is not None:
        if detect_new_device(record, known_devices):
            alerts.append("New device")

    risk_score = calculate_risk_score(alerts)
    risk_level = classify_risk(risk_score)

    return {
        "username": record["username"],
        "login_time": record["login_time"],
        "risk_score": risk_score,
        "risk_level": risk_level,
        "alerts": alerts
    }


if __name__ == "__main__":

    records = load_login_logs()

    # Store known locations and devices separately for each user
    user_locations = {}
    user_devices = {}

    print("CyberShield Login Anomaly Detection")
    print("===================================")

    for raw_record in records:

        record = normalize_login_record(raw_record)


        if not validate_login_record(record):
            print("Skipping invalid login record.")
            continue

        username = record["username"]

        # Retrieve the user's existing baseline
        known_locations = user_locations.get(username, set())
        known_devices = user_devices.get(username, set())

        # Analyse the login before updating the baseline
        result = analyse_login(
            record,
            known_locations,
            known_devices
        )

        print(f"\nUser: {result['username']}")
        print(f"Login time: {result['login_time']}")
        print(f"Risk Score: {result['risk_score']}/100")
        print(f"Risk level: {result['risk_level']}")

        if result["alerts"]:
            for alert in result["alerts"]:
                print(f"ALERT: {alert}")
        else:
            print("No suspicious behaviour detected.")

        # Only successful logins update the user's baseline
        if record["status"] == "success":

            user_locations.setdefault(username, set()).add(
                record["location"]
            )

            user_devices.setdefault(username, set()).add(
                record["device"]
            )
