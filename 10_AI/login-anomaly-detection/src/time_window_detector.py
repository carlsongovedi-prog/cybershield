from datetime import datetime, timedelta



def detect_failed_login_bursts(
    events,
    threshold=5,
    window_minutes=5
):
    """Detect repeated failed logins within a rolling time window."""


    # Group events by username
    user_events = {}


    for event in events:
        username = event["username"]


        user_events.setdefault(username, []).append(event)

    alerts = []

    #Analyse each user's events separately
    for username, login_events in user_events.items():


        # Sort events by timestamp
        sorted_events = sorted(
            login_events,
            key=lambda event: datetime.strptime(
                event["timestamp"],
                "%Y-%m-%dT%H:%M:%S"
            )
        )

        failed_events = []
        alert_triggered = False

        for event in sorted_events:


            event_time = datetime.strptime(
                event["timestamp"],
                "%Y-%m-%dT%H:%M:%S"
            )

            if event["event_type"] != "failed":
                continue


            #Remove failures older that the rolling window
            window_start = event_time - timedelta(
                minutes=window_minutes
            )


            failed_events = [
                failure_time
                for failure_time in failed_events
                if window_start <= failure_time <= event_time
            ]


            #Include the current failed event
            failed_events.append(event_time)


            # Reset alert state when the count falls below threshold
            if len(failed_events) < threshold:
                alert_triggered = False


            elif not alert_triggered:
                alerts.append({
                    "username": username,
                    "timestamp": event["timestamp"],
                    "failed_attempts": len(failed_events),
                    "window_minutes": window_minutes,
                    "alert": "Multiple failed logins within time window"
                })

                alert_triggered = True


            #Generate an alert when the threshold iss reached
            if len(failed_events) >= threshold and not alert_triggered:


                alerts.append({
                    "username": username,
                    "timestamp": event["timestamp"],
                    "failed_attempts": len(failed_events),
                    "window_minutes": window_minutes,
                    "alert": "Multiple failed logins within time window"
                })
                alert_triggered = True

    return alerts

def test_duplicate_alerts_are_suppressed(self):
    events = [
        self.create_event("brian", f"2026-12-08T10:0{i}:00")
        for i in range(7)
    ]

    alerts = detect_failed_login_bursts(events)

    self.assertEqual(len(alerts), 1)
    self.assertEqual(alerts[0]["failed_attempts"], 5)


if __name__ == "__main__":


    from event_processor import (
        load_login_events,
        normalize_login_event,
        validate_login_event
    )

    events = load_login_events()

    # Normalise and validate events
    valid_events = []

    for raw_event in events:
        event = normalize_login_event(raw_event)


        if validate_login_event(event):
            valid_events.append(event)

    # Run five-minute detection
    alerts = detect_failed_login_bursts(
        valid_events,
        threshold=5,
        window_minutes=5
    )

    print("CyberShield Time-Window Detection")
    print("=================================")


    if alerts:
        for alert in alerts:
            print(f"\nUser: {alert['username']}")
            print(f"Time: {alert['timestamp']}")
            print(f"Failed attempts: {alert['failed_attempts']}")
            print(f"Window: {alert['window_minutes']} minutes")
            print(f"Alert: {alert['alert']}")
    else:
        print("No suspicious login bursts detected.")
