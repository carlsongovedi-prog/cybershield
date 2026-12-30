# CyberShield Automotive CAN Bus Intrusion Detection System

**Project ID:** CSS-AUTP-001
**Organization:** CyberShield Security Solutions
**Platform:** Kali Linux on WSL 2
**Language:** Python
**CAN Interface:** SocketCAN (`vcan0`)
**Project Type:** Automotive Cybersecurity Training and Simulation

## 1. Project Overview

The CyberShield Automotive CAN Bus Intrusion Detection System is a Python-based security monitoring project designed to demonstrate how suspicious activity on a Controller Area Network (CAN) bus can be identified.

The project uses a virtual CAN interface (`vcan0`) to simulate CAN communication in a controlled laboratory environment.

It monitors CAN messages, identifies unknown CAN identifiers, detects unusually high message frequencies, and checks whether message payloads match predefined training baselines.

**Important:** This is a simulated training project. The approved CAN identifiers and expected payloads are illustrative laboratory values, not validated specifications for any real vehicle.

## 2. Project Objectives

- Understand basic automotive CAN bus communication.
- Monitor CAN traffic using Python.
- Identify unapproved CAN identifiers.
- Detect unusually frequent CAN messages.
- Identify unexpected CAN payloads.
- Record security events for investigation.
- Generate a security detection report.

## 3. Project Structure

```text
CSS-AUTP-001/
│
├── can_sender.py
├── can_monitor.py
├── can_ids_detector.py
├── can_detection_report.txt
├── can_intrusion.log
├── README.md
│
├── venv/
└── __pycache__/
```

The virtual environment and Python cache files are excluded from Git.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| python-can | CAN communication in Python |
| SocketCAN | Linux CAN interface |
| vcan0 | Virtual CAN testing interface |
| can-utils | CAN monitoring and message transmission |
| Kali Linux | Security testing environment |
| WSL 2 | Linux environment on Windows |

## 5. System Components

### 5.1 CAN Message Sender

File: `can_sender.py`

Sends sample CAN messages through the virtual CAN interface.

The simulated messages are:

| CAN ID | Payload |
|---|---|
| 123 | DEADBEEF |
| 456 | 01020304 |
| 321 | 10203040 |

### 5.2 CAN Traffic Monitor

File: `can_monitor.py`

Monitors incoming CAN messages and displays:

- Timestamp
- CAN identifier
- Data length (DLC)
- Message payload

### 5.3 CAN Intrusion Detection System

File: `can_ids_detector.py`

Implements four main detection checks:

**A. Unknown CAN ID Detection**

Identifies CAN identifiers that are not included in the training allowlist.

**B. High-Frequency Message Detection**

Monitors CAN message frequency using a five-second detection window.

The current training threshold is more than 10 messages within the window for an approved CAN ID.

**C. Unexpected Payload Detection**

Compares received payloads against predefined expected payloads.

| CAN ID | Expected payload |
|---|---|
| 123 | DEADBEEF |
| 456 | 01020304 |
| 321 | 10203040 |

An unexpected payload is recorded as a security anomaly.

**D. Security Logging and Reporting**

Security events are recorded in `can_intrusion.log`.

When the detector is stopped using `CTRL+C`, it generates `can_detection_report.txt` containing detection statistics and individual security events.

## 6. Installation and Setup

### Step 1: Install system dependencies

```bash
# Update the Kali package information.
sudo apt update

# Install CAN utilities.
sudo apt install can-utils
```

### Step 2: Navigate to the project

```bash
cd ~/cybershield/CSS-AUTP-001
```

### Step 3: Activate the Python virtual environment

```bash
source venv/bin/activate
```

If the virtual environment does not exist, create it:

```bash
# Create an isolated Python environment.
python3 -m venv venv

# Activate the environment.
source venv/bin/activate

# Install the Python CAN library.
pip install python-can
```

### Step 4: Configure the virtual CAN interface

```bash
# Load the virtual CAN kernel module.
sudo modprobe vcan

# Create the virtual CAN interface.
sudo ip link add dev vcan0 type vcan

# Bring the interface online.
sudo ip link set up vcan0
```

If `vcan0` already exists, do not create it again. Simply bring it online:

```bash
sudo ip link set up vcan0
```

Verify the interface:

```bash
ip link show vcan0
```

## 7. Running the Project

Use separate Kali terminal windows for the following tests.

### Terminal 1: Start the CAN monitor

```bash
cd ~/cybershield/CSS-AUTP-001
source venv/bin/activate

python3 can_monitor.py
```

### Terminal 2: Start the CAN sender

```bash
cd ~/cybershield/CSS-AUTP-001
source venv/bin/activate

python3 can_sender.py
```

The monitor should display the transmitted CAN messages.

### Run the intrusion detection system

In one terminal, start:

```bash
cd ~/cybershield/CSS-AUTP-001
source venv/bin/activate

python3 can_ids_detector.py
```

In another terminal, send baseline messages:

```bash
# Send expected training payloads.
cansend vcan0 123#DEADBEEF
cansend vcan0 456#01020304
cansend vcan0 321#10203040
```

## 8. Security Testing

### Test 1: Unexpected CAN Payload

Send an altered payload using an approved CAN identifier:

```bash
# Send an unexpected payload for CAN ID 123.
cansend vcan0 123#AABBCCDD
```

Expected detection:

```text
WARNING: UNEXPECTED PAYLOAD
CAN ID: 123
EXPECTED: DEADBEEF
RECEIVED: AABBCCDD
```

### Test 2: Unknown CAN Identifier

```bash
# Send a message using an identifier outside the training allowlist.
cansend vcan0 199#11223344
```

Expected result: an unknown CAN ID security event.

### Test 3: High-Frequency CAN Messages

```bash
# Generate more than 10 messages within a short period.
for i in $(seq 1 15); do
    cansend vcan0 123#DEADBEEF
done
```

Expected result: a high-frequency message alert if the messages arrive within the configured five-second window.

### Test 4: Review the Detection Report

Stop the detector with `CTRL+C`, then inspect:

```bash
cat can_detection_report.txt
```

Review the event log:

```bash
cat can_intrusion.log
```

## 9. Verified Payload Anomaly Test

The project successfully completed a simulated payload anomaly test.

Recorded results:

| Metric | Result |
|---|---:|
| Total CAN messages | 4 |
| Approved CAN messages | 4 |
| Unknown CAN messages | 0 |
| High-frequency alerts | 0 |
| Payload anomalies | 1 |

Detected event:

- **Type:** UNEXPECTED CAN PAYLOAD
- **CAN ID:** 123
- **Expected:** DEADBEEF
- **Observed:** AABBCCDD
- **Severity:** HIGH

This demonstrates that the detector can identify an unexpected payload even when the CAN identifier is approved.

## 10. Security Considerations and Limitations

- The system operates on a virtual CAN interface.
- The approved CAN IDs and payloads are illustrative training baselines.
- Payload comparison is not a substitute for vehicle-specific protocol analysis.
- An unexpected payload does not automatically prove malicious activity.
- The high-frequency threshold is a simple demonstration rule and requires tuning for real-world traffic.
- The current implementation is not validated for deployment in a production vehicle.
- Testing should only be performed in an authorized and controlled environment.

## 11. Future Improvements

Potential future development includes:

1. Configurable detection thresholds.
2. More advanced CAN payload anomaly analysis.
3. CAN message timing and sequence analysis.
4. Dashboard-based security monitoring.
5. Automated alert notifications.
6. Improved event severity classification.
7. Detection performance evaluation using larger simulated datasets.

## 12. Project Repository

**GitHub:**
https://github.com/carlsongovedi-prog/cybershield

**Project directory:**
`CSS-AUTP-001`

**Project:** CyberShield Automotive CAN Bus Intrusion Detection System

---

**Developed by CyberShield Security Solutions**
Automotive Cybersecurity Research and Training
