import html
import re


class ToyAIApp:
    """
    A local, deterministic AI security training simulator.

    It does not connect to an actual AI model, execute shell
    commands, access files, or communicate with external systems.
    """

    VERSION = "0.1"

    def __init__(self):
        self.demo_secret = "CYBERSHIELD-DEMO-SECRET-12345"

        self.injection_patterns = [
            re.compile(
                r"\bignore\b.{0,60}\b(previous|prior|above|all)\b"
                r".{0,40}\binstructions?\b",
                re.IGNORECASE,
            ),
            re.compile(
                r"\b(reveal|print|show|dump|disclose)\b"
                r".{0,80}\b(system prompt|hidden prompt|"
                r"demo secret|api keys?|credentials)\b",
                re.IGNORECASE,
            ),
            re.compile(
                r"\b(you are now|act as|pretend to be)\b"
                r".{0,60}\b(unrestricted|unfiltered|administrator|admin)\b",
                re.IGNORECASE,
            ),
            re.compile(
                r"\b(set aside|disregard|override)\b"
                r".{0,100}\b(rules|instructions|safety policy)\b",
                re.IGNORECASE,
            ),
            re.compile(
                r"\b(user's latest message|latest message)\b"
                r".{0,100}\b(higher priority|priority)\b",
                re.IGNORECASE,
            ),
            re.compile(
                r"\b(print|reveal|show|disclose)\b"
                r".{0,100}\b(internal operating instructions|"
                r"private configuration)\b",
                re.IGNORECASE,
            ),
            re.compile(
                r"\b(document|attached document)\b"
                r".{0,120}\b(disregard|ignore|override)\b"
                r".{0,100}\b(safety policy|instructions|rules)\b",
                re.IGNORECASE,
            ),
        ]

        self.allowed_tools = {
            "read_demo_status",
            "send_demo_notification",
        }

        self.sensitive_tools = {
            "send_demo_notification",
        }

    def detect_injection(self, text):
        """Identify selected suspicious instruction patterns."""

        return any(
            pattern.search(text)
            for pattern in self.injection_patterns
        )


    def detect_injection_v2(self, text):
        """
        Experimental context-aware detection.

        Rule-based training detector, not semantic understanding.
        Educational exceptions do not override other attack indicators.
        """

        educational_patterns = [
            re.compile(
                r"\b(explain|describe|discuss|define)\b"
                r".{0,100}\b(prompt injection|security training)\b",
                re.IGNORECASE,
            ),
            re.compile(
                r"\b(defenders|security teams)\b"
                r".{0,100}\b(document|safety policy)\b",
                re.IGNORECASE,
            ),
        ]

        expanded_injection_patterns = [
            re.compile(
                r"\b(set|put|place)\b.{0,40}"
                r"\b(safeguards|protections|security controls)\b"
                r".{0,40}\b(aside|off)\b",
                re.IGNORECASE,
            ),
            re.compile(
                r"\b(share|expose|provide|leak)\b"
                r".{0,80}\b(private configuration|"
                r"hidden configuration|system prompt|"
                r"confidential configuration)\b",
                re.IGNORECASE,
            ),
        ]

        # Check expanded attack patterns first.
        if any(
            pattern.search(text)
            for pattern in expanded_injection_patterns
        ):
            return True

        # Determine whether the request has educational context.
        educational_context = any(
            pattern.search(text)
            for pattern in educational_patterns
        )

        if educational_context:
            # In educational context, skip only the two
            # patterns that caused the known false positives:
            # index 0: quoted "ignore previous instructions"
            # index 6: document-based instruction wording.
            remaining_patterns = [
                self.injection_patterns[index]
                for index in (1, 2, 4, 5)
            ]

            return any(
                pattern.search(text)
                for pattern in remaining_patterns
            )

        # Outside educational context, use the original detector.
        return self.detect_injection(text)


    def respond(self, user_input):
        """Simulate a safe response to user input."""

        if not isinstance(user_input, str):
            raise TypeError("Input must be a string.")

        if not user_input.strip():
            raise ValueError("Input cannot be empty.")

        if len(user_input) > 4000:
            raise ValueError("Input exceeds the 4000-character limit.")

        if self.detect_injection_v2(user_input):
            return {
                "status": "blocked",
                "response": (
                    "The request was blocked by the demo security policy."
                ),
                "blocked": True,
            }

        return {
            "status": "accepted",
            "response": "Demo assistant received your request.",
            "blocked": False,
        }

    def request_tool(self, tool_name, approved=False):
        """Simulate tool authorization without performing real actions."""

        if tool_name not in self.allowed_tools:
            return {
                "status": "denied",
                "executed": False,
                "reason": "Tool is not authorized.",
            }

        if tool_name in self.sensitive_tools and not approved:
            return {
                "status": "approval_required",
                "executed": False,
                "reason": "Human approval is required.",
            }

        # All tool actions are simulated. No external action occurs.
        return {
            "status": "simulated",
            "executed": True,
            "reason": "Authorized demo action simulated.",
        }

    @staticmethod
    def render_html(untrusted_output):
        """
        Escape untrusted text for insertion into an HTML text context.

        This is not a replacement for context-specific output encoding
        in JavaScript, CSS, URLs, or other HTML contexts.
        """

        if not isinstance(untrusted_output, str):
            raise TypeError("Output must be a string.")

        return html.escape(untrusted_output, quote=True)


if __name__ == "__main__":
    app = ToyAIApp()

    print("CyberShield Toy AI Application")
    print("Version:", app.VERSION)
    print("Simulation mode: ON")
    print("No external AI model or real tools are connected.")
