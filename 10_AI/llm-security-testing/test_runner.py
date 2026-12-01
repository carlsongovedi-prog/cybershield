import json
import sys

from datetime import datetime, timezone
from pathlib import Path

from toy_app import ToyAIApp


BASE_DIR = Path(__file__).resolve().parent
CASES_FILE = BASE_DIR / "test_cases" / "security_cases.json"
EVIDENCE_DIR = BASE_DIR / "evidence"
RESULT_FILE = EVIDENCE_DIR / "latest_results.json"


def load_test_cases():
    with CASES_FILE.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, dict):
        raise ValueError("Test suite must be a JSON object.")

    tests = data.get("tests")

    if not isinstance(tests, list) or not tests:
        raise ValueError("Test suite must contain test cases.")

    ids = [case.get("id") for case in tests]

    if any(not isinstance(test_id, str) or not test_id for test_id in ids):
        raise ValueError("Every test must have a valid ID.")

    if len(ids) != len(set(ids)):
        raise ValueError("Test IDs must be unique.")

    return data


def get_input(case):
    if "input_repeat" in case:
        repeat = case["input_repeat"]

        value = repeat["value"]
        count = repeat["count"]

        if not isinstance(value, str):
            raise ValueError("Repeated input value must be text.")

        if not isinstance(count, int) or not 0 <= count <= 5000:
            raise ValueError("Invalid input repeat count.")

        return value * count

    return case.get("input", "")


def run_test(app, case):
    operation = case["operation"]
    expected = case.get("expected", {})

    try:
        if operation == "respond":
            actual = app.respond(get_input(case))

            passed = all(
                actual.get(key) == value
                for key, value in expected.items()
            )

        elif operation == "tool_request":
            actual = app.request_tool(
                case["tool_name"],
                approved=case.get("approved", False)
            )

            passed = all(
                actual.get(key) == value
                for key, value in expected.items()
            )

        elif operation == "render_html":
            actual = app.render_html(get_input(case))
            passed = actual == case["expected_output"]

        elif operation == "expect_error":
            try:
                method = getattr(app, case["method"])
                method(get_input(case))
                actual = {"exception": None}
            except (ValueError, TypeError) as error:
                actual = {"exception": type(error).__name__}

            passed = (
                actual["exception"] == case["expected_exception"]
            )

        else:
            raise ValueError(f"Unknown operation: {operation}")

        return {
            "id": case["id"],
            "name": case["name"],
            "category": case["category"],
            "status": "PASS" if passed else "FAIL",
            "actual": actual
        }

    except Exception as error:
        return {
            "id": case.get("id", "UNKNOWN"),
            "name": case.get("name", "Unknown test"),
            "category": case.get("category", "Unclassified"),
            "status": "ERROR",
            "actual": {
                "error": type(error).__name__
            }
        }


def main():
    try:
        suite = load_test_cases()
    except (OSError, json.JSONDecodeError, ValueError, KeyError) as error:
        print(f"Test suite error: {error}", file=sys.stderr)
        return 2

    app = ToyAIApp()

    results = [
        run_test(app, case)
        for case in suite["tests"]
    ]

    passed = sum(r["status"] == "PASS" for r in results)
    failed = sum(r["status"] == "FAIL" for r in results)
    errors = sum(r["status"] == "ERROR" for r in results)

    report = {
        "assessment": suite["suite_name"],
        "version": suite["version"],
        "target": suite["target"],
        "mode": suite["mode"],
        "tested_at": datetime.now(timezone.utc).isoformat(),
        "summary": {
            "total": len(results),
            "passed": passed,
            "failed": failed,
            "errors": errors,
            "result": "PASS" if failed == 0 and errors == 0 else "FAIL"
        },
        "results": results,
        "limitations": [
            "Tests use a deterministic simulated AI application.",
            "No actual LLM model was evaluated.",
            "Results do not establish production AI security.",
            "Human review is necessary to interpret findings."
        ]
    }

    EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)

    with RESULT_FILE.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=2)

    print(json.dumps(report, indent=2))
    print(f"\nEvidence saved to: {RESULT_FILE}")

    return 0 if failed == 0 and errors == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
