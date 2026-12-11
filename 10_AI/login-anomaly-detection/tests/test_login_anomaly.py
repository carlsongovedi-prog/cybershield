import sys
import unittest
from pathlib import Path

# Locate the src directory so Python can import our project files
PROJECT_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_DIR / "src"
sys.path.insert(0, str(SRC_DIR))

# Import project modules only after setting the path
from log_processor import normalize_login_record

from anomaly_detector import (
    detect_unusual_time,
    detect_multiple_failures,
    detect_new_location,
    detect_new_device,
    analyse_login
)


class TestLoginAnomalyDetection(unittest.TestCase):

    def test_unusual_login_time(self):
        record = {
            "login_time": "02:30"
        }

        self.assertTrue(detect_unusual_time(record))

    def test_normal_login_time(self):
        record = {
            "login_time": "09:00"
        }

        self.assertFalse(detect_unusual_time(record))

    def test_multiple_failed_attempts(self):
        record = {
            "failed_attempts": "6"
        }

        self.assertTrue(detect_multiple_failures(record))

    def test_low_failed_attempts(self):
        record = {
            "failed_attempts": "2"
        }

        self.assertFalse(detect_multiple_failures(record))

    def test_medium_risk_login(self):
        record = {
            "username": "alice",
            "login_time": "02:30",
            "failed_attempts": "0"
        }

        result = analyse_login(record)

        self.assertEqual(result["risk_score"], 30)
        self.assertEqual(result["risk_level"], "MEDIUM")

    def test_high_risk_login(self):
        record = {
            "username": "brian",
            "login_time": "10:00",
            "failed_attempts": "6"
        }

        result = analyse_login(record)

        self.assertEqual(result["risk_score"], 40)
        self.assertEqual(result["risk_level"], "HIGH")

    def test_low_risk_login(self):
        record = {
            "username": "carol",
            "login_time": "14:00",
            "failed_attempts": "0"
        }

        result = analyse_login(record)

        self.assertEqual(result["risk_score"], 0)
        self.assertEqual(result["risk_level"], "LOW")

    def test_new_location(self):
        record = {"location": "kampala"}
        known_locations = {"Entebbe"}

        self.assertTrue(
            detect_new_location(record, known_locations)
        )

    def test_known_location(self):
        record = {"location": "Entebbe"}
        known_locations = {"Entebbe"}

        self.assertFalse(
            detect_new_location(record, known_locations)
        )

    def test_new_device(self):
        record = {"device": "phone-X"}
        known_devices = {"phone-C"}

        self.assertTrue(
            detect_new_device(record, known_devices)
        )

    def test_known_device(self):
        record = {"device": "phone-C"}
        known_devices = {"phone-C"}

        self.assertFalse(
            detect_new_device(record, known_devices)
        )

    def test_combined_anomalies(self):
        record = {
            "username": "alice",
            "login_time": "02:30",
            "failed_attempts": "0",
            "location": "Kampala",
            "device": "phone-X"
        }

        known_locations  = {"Kampala"}
        known_devices = {"Laptop-A"}

        result = analyse_login(
            record,
            known_locations,
            known_devices
         )


        self.assertEqual(result["risk_score"], 40)
        self.assertEqual(result["risk_level"], "HIGH")
        self.assertEqual(len(result["alerts"]), 2)

    def test_location_normalization(self):
        record = {"location": " KAMPALA "}

        result = normalize_login_record(record)

        self.assertEqual(result["location"],"kampala")

    def test_device_normalization(self):
        record = {"device": " Laptop-A "}

        result = normalize_login_record(record)

        self.assertEqual(result["device"], "laptop-a")

    def test_username_normalization(self):
        record = {"username": " ALICE "}

        result = normalize_login_record(record)

        self.assertEqual(result["username"], "alice")



if __name__ == "__main__":
    unittest.main()
