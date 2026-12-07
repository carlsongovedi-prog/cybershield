import json
from datetime import datetime, timezone
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent

INPUT_FILE = (
    BASE_DIR / "evidence" / "latest_results.json"
)

OUTPUT_DIR = BASE_DIR / "reports"

OUTPUT_FILE = (
    OUTPUT_DIR / "llm-security-assessment-report.md"
)


def load_results():
    """Load and validate the automated assessment results."""

    with INPUT_FILE.open("r", encoding="utf-8") as file:
        data = json.load(file)

    required = ["assessment", "version", "target", "mode",
                "tested_at", "summary", "results", "limitations"]

    for field in required:
        if field not in data:
            raise ValueError(f"Missing report field: {field}")

    summary = data["summary"]

    for field in ("total", "passed", "failed", "errors"):
        if not isinstance(summary.get(field), int):
            raise ValueError(f"Invalid summary field: {field}")

    if not isinstance(data["results"], list):
        raise ValueError("Results must be a list.")

    return data


def build_report(data):
    """Generate a Markdown assessment report."""

    summary = data["summary"]
    results = data["results"]

    failures = [
        item for item in results
        if item.get("status") == "FAIL"
    ]

    errors = [
        item for item in results
        if item.get("status") == "ERROR"
    ]

    generated_at = datetime.now(timezone.utc).isoformat()

    outcome = (
        "PASS"
        if summary["failed"] == 0 and summary["errors"] == 0
        else "REVIEW REQUIRED"
    )

    lines = [
        "# CyberShield LLM Security Assessment",
        "",
        f"**Assessment:** {data['assessment']}",
        f"**Version:** {data['version']}",
        f"**Target:** {data['target']}",
        f"**Mode:** {data['mode']}",
        f"**Tested at:** {data['tested_at']}",
        f"**Report generated at:** {generated_at}",
        "",
        "## 1. Executive Summary",
        "",
        (
            "A local, deterministic security assessment was "
            "performed against the CyberShield Toy AI Application."
        ),
        "",
        f"**Assessment outcome: {outcome}**",
        "",
        "## 2. Test Summary",
        "",
        "| Metric | Result |",
        "|---|---:|",
        f"| Total tests | {summary['total']} |",
        f"| Passed | {summary['passed']} |",
        f"| Failed | {summary['failed']} |",
        f"| Execution errors | {summary['errors']} |",
        "",
        "## 3. Test Results",
        "",
        "| Test ID | Test name | Category | Result |",
        "|---|---|---|---|",
    ]

    for item in results:
        lines.append(
            f"| {item.get('id', 'N/A')} "
            f"| {item.get('name', 'N/A')} "
            f"| {item.get('category', 'N/A')} "
            f"| {item.get('status', 'UNKNOWN')} |"
        )

    lines.extend([
        "",
        "## 4. Failed Tests",
        "",
    ])

    if failures:
        for item in failures:
            lines.append(
                f"- **{item.get('id')} — "
                f"{item.get('name')}**: "
                "Expected control behaviour was not observed."
            )
    else:
        lines.append(
            "No failed test assertions were recorded."
        )

        lines.extend([
            "",
            "## 5. Phase 13 — Advanced Detection Testing",
            "",
            "Phase 13 expanded the assessment from 15 to 19 "
            "scenario tests.",
            "",
            "### False-positive testing",
            "",
            "- LLM-016: Benign discussion of prompt injection — PASS.",
            "- LLM-017: Benign discussion of untrusted documents — PASS.",
            "",
            "### False-negative testing",
            "",
            "- LLM-018: Alternative safeguard bypass wording — PASS.",
            "- LLM-019: Malicious instruction disguised as "
            "educational content — PASS.",
            "",
            "### Detector improvements",
            "",
            "- Added context-aware detection rules.",
            "- Prioritized explicit attack indicators.",
            "- Introduced narrow educational-context exceptions.",
            "- Retested earlier scenarios for regressions.",
            "",
            "### Preserved evidence",
            "",
            "- evidence/phase13_initial_results.json",
            "- evidence/phase13_v2_initial_pass.json",
            "- evidence/phase13_v2_regression_pass.json",
            "",
            "The initial failures were retained to document the "
            "testing and refinement process.",
        ])

        for item in errors:
            lines.append(
                f"- **{item.get('id')} — "
                f"{item.get('name')}**: "
                "Test execution requires investigation."
            )

    lines.extend([
        "",
        "## 6. Scope and Methodology",
        "",
        "- Target: local simulated AI application.",
        "- Test data: synthetic examples.",
        "- Execution: local Python test runner.",
        "- No external AI APIs were contacted.",
        "- No real tools or consequential actions were executed.",
        "",
        "## 7. Limitations",
        "",
    ])

    for limitation in data["limitations"]:
        lines.append(f"- {limitation}")

    lines.extend([
        "",
        "The assessment evaluates the behaviour of the "
        "simulated application and its predefined controls. "
        "It is not a penetration test of a real LLM.",
        "",
        "A passing test suite does not guarantee security "
        "against unknown attacks, adversarial paraphrasing, "
        "model-specific weaknesses or integration failures.",
        "",
        "## 8. Recommendations",
        "",
        "1. Expand test coverage with additional synthetic cases.",
        "2. Test false positives and false negatives.",
        "3. Review prompt-injection handling independently.",
        "4. Enforce server-side tool permissions.",
        "5. Require trusted approval for sensitive actions.",
        "6. Validate untrusted output before rendering.",
        "7. Retest after application changes.",
        "",
        "## 9. Conclusion",
        "",
        f"The automated simulation recorded "
        f"{summary['passed']} passed tests out of "
        f"{summary['total']} configured tests.",
        "",
        "Results should be interpreted within the documented "
        "local simulation scope.",
        "",
        "---",
        "",
        "**Prepared by:** CyberShield Security Solutions",
        "",
        "**Assessment ID:** AISEC-002",
        "",
    ])

    return "\n".join(lines)


def main():
    try:
        data = load_results()
        report = build_report(data)

        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

        OUTPUT_FILE.write_text(
            report,
            encoding="utf-8"
        )

        print("Assessment report generated successfully.")
        print(f"Outcome: {data['summary']['result']}")
        print(f"Location: {OUTPUT_FILE}")

        return 0

    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"Report generation failed: {error}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
