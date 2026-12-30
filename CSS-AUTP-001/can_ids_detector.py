import can
import logging
from datetime import datetime

# Define the CAN IDs permitted in our training environment.
allowed_ids = {
    0x123,
    0x456,
    0x321
}

# Define expected payloads for our simulated CAN messages.
expected_payloads = {
    0x123: "DEADBEEF",
    0x456: "01020304",
    0x321: "10203040"
}

# Store the number of messages received from each CAN ID.
message_counts ={}

#Store the starting time of each CAN ID counting window
window_start_times = {}

# Configure our training detection thresholds.
WINDOW_SECONDS = 5
MESSAGE_LIMIT = 10

#Track whether an alert has already been raised for each CAN ID.
alert_raised = {}

# Track overrall detection statistics.
total_messages = 0
approved_messages = 0
unknown_messages = 0
high_frequency_alerts = 0

# Count unexpected CAN payloads.
payload_anomalies = 0

# Prevent repeated alerts for the same unexpected payload
payload_alerted = set()

# Store individual security events for the final report.
security_events = []

# Configure security event logging.
logging.basicConfig(
    filename="can_intrusion.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

#Create a logger for CyberShield.
logger = logging.getLogger("CyberShield_CAN_IDS")

# Connect to the virtual CAN interface.
bus = can.interface.Bus(
    channel="vcan0",
    interface="socketcan"
)

print("CyberShield CAN Intrusion Detection System")
print("Monitoring CAN traffic on vcan0...")
print("Press CTRL+c to stop.\n")

try:
    # Continuously monitor incoming CAN messages.
    while True:
        message = bus.recv(timeout=1)

        # Process a message only when one is received.
        if message is not None:
            # Count every CAN message received.
            total_messages += 1

            # Record the time the message was received.
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            #Extract the CAN identifier.
            can_id = message.arbitration_id

            # Check whether the CAN ID is in our approved baseline.
            if can_id not in allowed_ids:
                unknown_messages += 1

                # Raise an alert for an unknown CAN identifier.
                print(
                    f"[{timestamp}] ALERT: "
                    f"Unknown CAN ID detected: {can_id:03x}"
                )

                #Record the unknown CAN ID alert in the security log.
                logger.warning(
                    f"Unknown CAN ID detected: {can_id:03X}"
                )
                # Store the unknown CAN ID event for investigation.
                security_events.append({
                    "type": "UNKNOWN CAN ID",
                    "can_id": f"{can_id:03X}",
                    "severity": "HIGH",
                    "timestamp": timestamp
                })

            else:
                approved_messages += 1
                #Read the payload received from the CAN message.
                observed_payload = message.data.hex().upper()

                #Get the expected payload for this approved CAN ID.
                expected_payload = expected_payloads[can_id]

                # Check whether the received payload differs from our lab baseline.
                if observed_payload != expected_payload:

                    # Identify this CAN ID and unexpected payload combination.
                    payload_key = (can_id, observed_payload)

                    # Raise an alert only once for this combination during this run.
                    if payload_key not in payload_alerted:
                        payload_anomalies += 1
                        payload_alerted.add(payload_key)

                        # Record the anomaly for the security report.
                        security_events.append({
                            "type": "UNEXPECTED CAN PAYLOAD",
                            "can_id": f"{can_id:03X}",
                            "severity": "HIGH",
                            "timestamp": timestamp,
                            "expected_payload": expected_payload,
                            "observed_payload": observed_payload
                        })

                        # Display and log the unexpected payload.
                        print(
                            f"[{timestamp}] WARNING: UNEXPECTED PAYLOAD "
                            f"CAN ID: {can_id:03X} "
                            f"EXPECTED: {expected_payload} "
                            f"RECEIVED: {observed_payload}"
                        )

                        logger.warning(
                            f"Unexpected payload for CAN ID {can_id:03X}: "
                            f"expected {expected_payload}, received {observed_payload}"
                        )
                # Get the current time for frequency monitoring.
                current_time = datetime.now().timestamp()

                # Start tracking this CAN ID if it has not been seen before
                if can_id not in message_counts:
                    message_counts[can_id] = 0
                    window_start_times[can_id] = current_time
                    alert_raised[can_id] = False

                # Calculate how much time has passed in current window
                elapsed_time = current_time - window_start_times[can_id]

                #Reset the counter when the five-second window expires
                if elapsed_time >= WINDOW_SECONDS:
                    message_counts[can_id] = 0
                    window_start_times[can_id] = current_time

                    # Allow a new alert in the new detection window.
                    alert_raised[can_id] = False

                # Increase the message count for this CAN ID
                message_counts[can_id] += 1

                # Check whether the message frequency exceeds our threshold.
                if message_counts[can_id] > MESSAGE_LIMIT:

                    # Only raise alert if one hasn't already been raised
                    if not alert_raised[can_id]:

                        # Display high frequency alert
                        print(
                            f"[{timestamp}] ALERT: "
                            f"High CAN message frequency detected! "
                            f"ID: {can_id:03X} "
                            f"COUNT: {message_counts[can_id]} "
                            f"WINDOW: {WINDOW_SECONDS}s"
                        )

                        # Record the alert in security log
                        logger.warning(
                            f"High CAN message frequency detected! "
                            f"ID: {can_id:03X} "
                            f"COUNT: {message_counts[can_id]} "
                            f"WINDOW: {WINDOW_SECONDS}s"
                        )

                        # Remember that alert has already been raised
                        alert_raised[can_id] = True
                        high_frequency_alerts += 1

                        #Store the high-frequency event for investigation.
                        security_events.append({
                            "type": "HIGH MESSAGE FREQUENCY",
                            "can_id": f"{can_id:03X}",
                            "severity": "HIGH",
                            "timestamp": timestamp,
                            "message_count": message_counts[can_id],
                            "window_seconds": WINDOW_SECONDS
                        })

                else:

                    # Display normal approved CAN traffic.
                    print(
                        f"[{timestamp}] NORMAL: "
                        f"CAN ID: {can_id:03X} "
                        f"DATA: {message.data.hex().upper()} "
                        f"COUNT: {message_counts[can_id]}"
                    )


except KeyboardInterrupt:
    print("\nCyberShield CAN Intrusion Detection System stopped.")

    # Display the final detection statistics.
    print("\n==========CYBERSHIELD DETECTION SUMMARY==========")
    print(f"Total CAN messages received: {total_messages}")
    print(f"Approved CAN messages:       {approved_messages}")
    print(f"Unknown CAN messages:        {unknown_messages}")
    print(f"High-frequency alerts:       {high_frequency_alerts}")
    #Display the no. of unexpected CAN payloads detected.
    print(f"Payload anomalies:            {payload_anomalies}")
    print("===================================================")

    # Save the final detection statistics to a report file.
    with open("can_detection_report.txt", "w") as report:

        report.write("CYBERSHIELD CAN INTRUSION DETECTION REPORT\n")
        report.write("=" * 50 + "\n")

        # Record the report generation time.
        report.write(f"Report generated: {datetime.now()}\n\n")

        # Record the detection statistics.
        report.write(f"Total CAN messages received: {total_messages}\n")
        report.write(f"Approved CAN messages: {approved_messages}\n")
        report.write(f"Unknown CAN messages: {unknown_messages}\n")
        report.write(f"High-frequency alerts: {high_frequency_alerts}\n")
        #Save the payload anomaly count in the report.
        report.write(f"Payload anomalies: {payload_anomalies}\n")

        # Add individual security events to the report.
        report.write("\nSECURITY EVENT DETAILS\n")
        report.write("=" * 50 + "\n")

        if security_events:
            #Write each detected security event.
            for index, event in enumerate(security_events, start=1):
                report.write(f"\nEvent {index}\n")
                report.write(f"Type: {event['type']}\n")
                report.write(f"CAN ID: {event['can_id']}\n")
                report.write(f"Severity: {event['severity']}\n")
                report.write(f"Timestamp: {event['timestamp']}\n")

                # Include expected and observed payloads when available.
                if "expected_payload" in event:
                    report.write(
                        f"Expected Payload: {event['expected_payload']}\n"
                    )
                    report.write(
                        f"Observed Payload: {event['observed_payload']}\n"
                    )
                # Include frequency details when available.
                if "message_count" in event:
                    report.write(
                        f"Message Count: {event['message_count']}\n"
                    )
                    report.write(
                        f"Detection window: {event['window_seconds']} seconds\n"
                    )
        else:
            report.write("No security events detected.\n")

        report.write("=" * 50 + "\n")

    print("\nDetection report saved to can_detection_report.txt")

finally:
    # close the CAN connection safely.
    bus.shutdown()
