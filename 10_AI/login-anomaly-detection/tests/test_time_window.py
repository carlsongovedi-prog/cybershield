import sys
import unittest
from pathlib import Path

# Locate the source directory
PROJECT_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_DIR / "src"
sys.path.insert(0, str(SRC_DIR))

from time_window_detector import detect_failed_login_bursts


class TestTimeWindowDetection(unittest.TestCase):

    def create_event(self, username, timestamp, event_type="failed"):
        """Create a sample login event."""

        return {
            "username": username,
            "timestamp": timestamp,
            "event_type": event_type,
            "location": "kampala",
            "device": "laptop-a"
        }

    def test_five_failures_within_window(self):

        events = [
            self.create_event("brian", f"2026-12-08T10:0{i}:00")
            for i in range(5)
        ]

        alerts = detect_failed_login_bursts(events)

        self.assertEqual(len(alerts), 1)
        self.assertEqual(alerts[0]["username"], "brian")
        self.assertEqual(alerts[0]["failed_attempts"], 5)

    def test_four_failures_no_alert(self):

        events = [
            self.create_event("alice", f"2026-12-08T11:0{i}:00")
            for i in range(4)
        ]

        alerts = detect_failed_login_bursts(events)

        self.assertEqual(len(alerts), 0)

    def test_failures_outside_window_no_alert(self):

        events = [
            self.create_event("carol", "2026-12-08T12:00:00"),
            self.create_event("carol", "2026-12-08T12:02:00"),
            self.create_event("carol", "2026-12-08T12:04:00"),
            self.create_event("carol", "2026-12-08T12:06:00"),
            self.create_event("carol", "2026-12-08T12:08:00")
        ]

        alerts = detect_failed_login_bursts(events)

        self.assertEqual(len(alerts), 0)

    def test_users_are_analysed_independently(self):

        events = [
            self.create_event("brian", f"2026-12-08T10:0{i}:00")
            for i in range(3)
        ]

        events += [
            self.create_event("alice", f"2026-12-08T10:0{i}:00")
            for i in range(3)
        ]

        alerts = detect_failed_login_bursts(events)

        self.assertEqual(len(alerts), 0)

    def test_duplicate_alerts_are_suppressed(self):

        events = [
            self.create_event("brian", f"2026-12-08T10:0{i}:00")
            for i in range(7)
        ]

        alerts = detect_failed_login_bursts(events)

        self.assertEqual(len(alerts), 1)
        self.assertEqual(alerts[0]["failed_attempts"], 5)


    def test_new_burst_generates_new_alert(self):

        first_burst = [
            self.create_event("brian", f"2026-12-08T10:0{i}:00")
            for i in range(5)
        ]

        second_burst = [
            self.create_event("brian", f"2026-12-08T10:1{i}:00")
            for i in range(5)
        ]

        events = first_burst + second_burst

        alerts = detect_failed_login_bursts(events)

        self.assertEqual(len(alerts), 2)


if __name__ == "__main__":
    unittest.main()
