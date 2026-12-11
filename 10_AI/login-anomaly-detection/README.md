# CyberShield Login Anomaly Detection System

**Project ID:** CSS-LAD-001
**Version:** 0.2
**Category:** AI Security / Security Operations
**Status:** Prototype – Tested Locally

## 1. Project Overview

The CyberShield Login Anomaly Detection System is a Python-based security monitoring prototype designed to identify potentially suspicious login behaviour.

It analyses login records and authentication events to identify unusual login times, repeated failed login attempts, unfamiliar login locations, unfamiliar devices, and repeated authentication failures within a rolling time window.

The project demonstrates foundational security monitoring, event processing, anomaly detection, risk scoring, and automated testing.

## 2. Objectives

- Process and validate login records.
- Identify potentially suspicious authentication behaviour.
- Assign illustrative risk scores to detected anomalies.
- Detect repeated failed logins within a configurable time window.
- Reduce duplicate alerts during an ongoing failure burst.
- Produce testable and maintainable detection logic.

## 3. Detection Capabilities

### Original Login Anomaly Detection

The system checks for:

| Detection | Illustrative risk points |
|---|---:|
| Unusual login time | 30 |
| Multiple failed attempts | 40 |
| New location | 20 |
| New device | 10 |

Risk classification:

- LOW: Below 20
- MEDIUM: 20–39
- HIGH: 40–100

These values are prototype scoring weights, not validated industry standards.

### Time-Window Detection

The event-based detector:

- Groups authentication events by username.
- Sorts events chronologically.
- Tracks failed login attempts using a rolling time window.
- Generates an alert when the configured threshold is reached.
- Suppresses duplicate alerts during an ongoing burst.
- Allows a new alert when a later independent burst occurs.

Default configuration:

- Threshold: 5 failed attempts.
- Window: 5 minutes.

## 4. Project Structure

```text
login-anomaly-detection/
├── data/
│   ├── login_logs.csv
│   └── login_events.csv
├── src/
│   ├── log_processor.py
│   ├── event_processor.py
│   ├── anomaly_detector.py
│   ├── risk_scoring.py
│   └── time_window_detector.py
├── tests/
│   ├── test_login_anomaly.py
│   └── test_time_window.py
├── reports/
└── README.md
```

## 5. Technologies

- Python
- CSV data processing
- Python datetime module
- Python unittest framework
- Git and GitHub
- Kali Linux on WSL development environment

## 6. Running the Project

Activate the project's Python virtual environment, then run:

```bash
python 10_AI/login-anomaly-detection/src/anomaly_detector.py
```

Run the event-based detector:

```bash
python 10_AI/login-anomaly-detection/src/time_window_detector.py
```

Run all tests:

```bash
python -m unittest discover -s 10_AI/login-anomaly-detection/tests -v
```

## 7. Testing

The current prototype has 21 automated tests:

- 15 tests for original login anomaly detection.
- 6 tests for time-window detection.

The tests cover normal login behaviour, unusual login times, failed attempts, unfamiliar devices and locations, rolling-window thresholds, duplicate alert suppression, and independent subsequent bursts.

**Latest recorded test result:** 21 tests passed.

## 8. Security and Ethical Considerations

This project uses synthetic login data for local development and testing.

It is intended for authorised security monitoring and defensive analysis. It does not attempt to access external accounts, systems, or authentication services.

Production deployment would require appropriate authorisation, privacy controls, secure log handling, access controls, monitoring, and operational validation.

## 9. Current Limitations

- Uses synthetic CSV datasets.
- Does not ingest live authentication logs.
- Does not yet use machine learning.
- Does not include a web dashboard.
- Uses illustrative risk-scoring weights.
- Timestamps currently use a fixed format without timezone information.
- Has not undergone production-scale performance or security validation.

## 10. Future Development

- SQLite or PostgreSQL event storage.
- Live authentication log ingestion.
- Alert management dashboard.
- Email notifications.
- Machine-learning-based anomaly detection.
- Improved timestamp and timezone handling.
- User and device behavioural baselines.
- Integration with SIEM platforms.

## 11. Project Ownership

**CyberShield Security Solutions**

A defensive cybersecurity engineering project developed as part of CyberShield's security monitoring and AI security portfolio.
