import can
import time

# Connect to our virtual CAN interface.
bus = can.interface.Bus(
    channel="vcan0",
    interface="socketcan"
)

# Simulated vehicle CAN messages.
messages = [
    can.Message(
        arbitration_id=0x123,
        data=[0xDE, 0xAD, 0xBE, 0xEF],
        is_extended_id=False
    ),
    can.Message(
        arbitration_id=0x456,
        data=[0x01, 0x02, 0x03, 0x04],
        is_extended_id=False
    ),
    can.Message(
        arbitration_id=0x321,
        data=[0x10, 0x20, 0x30, 0x40],
        is_extended_id=False
    )
]

try:
    # Send each message through vcan0.
    for message in messages:
        bus.send(message)

        print(
            f"Sent ID: {message.arbitration_id:03x} "
            f"Data: {message.data.hex().upper()}"
        )

        # Pause briefly between messages.
        time.sleep(1)

finally:
    #Close the CAN connection safely.
    bus.shutdown()
