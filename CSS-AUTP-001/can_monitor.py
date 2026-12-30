import can
from datetime import datetime


# Connect to the virtual CAN interface.
bus = can.interface.Bus(
    channel="vcan0",
    interface="socketcan"
)

print("CyberShield CAN Monitor Started")
print("Listening for CAN messages on vcan0...")
print("Press CTRL+C to stop.\n")

try:
    # Continuously listen for incoming CAN messages.
    while True:
        message = bus.recv(timeout=1)

        # Process the message if one is received.
        if message is not None:

            # Record the time the message was received.
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # Extract the CAN identifier.
            can_id = message.arbitration_id

            # Extract the payload and convert it to hexadecimal.
            payload = message.data.hex().upper()

            #Get the number of bytes in the payload.
            data_length = len(message.data)

            # Display the captured message.
            print(
                f"[{timestamp}] "
                f"ID: {can_id:03x} "
                f"DLC: {data_length} "
                f"DATA: {payload}"
            )

except KeyboardInterrupt:
    print("\nCyberShield CAN Monitor stopped.")

finally:
    # Close the CAN connection safely.
    bus.shutdown()
