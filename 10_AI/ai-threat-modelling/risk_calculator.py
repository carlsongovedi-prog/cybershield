import csv
import sys

from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent

REGISTER = BASE_DIR / "risk_register.csv"
REPORT_DIR = BASE_DIR / "reports"
EVIDENCE_DIR = BASE_DIR / "evidence"

REPORT_FILE = REPORT_DIR / "risk_assessment.md"
EVIDENCE_FILE = EVIDENCE_DIR / "scored_risk_register.csv"

PRIORITY_BANDS = {
    "Low": (1, 4),
    "Medium": (5, 9),
    "High": (10, 15),
    "Critical": (16, 25),
}

REQUIRED_FIELDS = [
    "Threat_ID",
    "Threat",
    "Category",
    "Asset",
    "Impact",
    "Likelihood",
    "Risk_Score",
    "Initial_Priority",
    "Status",
]


def calculate_score(impact, likelihood):
    """Calculate risk using impact multiplied by likelihood."""

    for name, value in [
        ("Impact", impact),
        ("Likelihood", likelihood),
    ]:
        if type(value) is not int or not 1 <= value <= 5:
            raise ValueError(
                f"{name} must be an integer between 1 and 5."
            )

    return impact * likelihood


def classify_priority(score):
    """Assign a priority according to the defined risk bands."""

    if type(score) is not int or not 1 <= score <= 25:
        raise ValueError("Risk score must be between 1 and 25.")

    for priority, (minimum, maximum) in PRIORITY_BANDS.items():
        if minimum <= score <= maximum:
            return priority

    raise ValueError("Unable to classify risk score.")


def load_risks():
    """Read and validate the original CSV risk register."""

    records = []
    seen_ids = set()

    with REGISTER.open(
        "r", newline="", encoding="utf-8"
    ) as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("Risk register has no header.")

        missing = set(REQUIRED_FIELDS) - set(reader.fieldnames)

        if missing:
            raise ValueError(
                f"Missing CSV columns: {', '.join(sorted(missing))}"
            )

        for line, row in enumerate(reader, start=2):
            threat_id = row["Threat_ID"].strip()

            if not threat_id:
                raise ValueError(f"Missing Threat_ID at line {line}.")

            if threat_id in seen_ids:
                raise ValueError(f"Duplicate Threat_ID: {threat_id}")

            seen_ids.add(threat_id)

            try:
                impact = int(row["Impact"])
                likelihood = int(row["Likelihood"])
                recorded_score = int(row["Risk_Score"])
            except (ValueError, TypeError):
                raise ValueError(
                    f"Invalid numeric rating at CSV line {line}."
                )

            calculated_score = calculate_score(
                impact, likelihood
            )

            calculated_priority = classify_priority(
                calculated_score
            )

            recorded_priority = row["Initial_Priority"].strip()

            if recorded_score != calculated_score:
                score_status = "MISMATCH"
            else:
                score_status = "MATCH"

            if recorded_priority.casefold() != calculated_priority.casefold():
                priority_status = "MISMATCH"
            else:
                priority_status = "MATCH"

            records.append({
                "Threat_ID": threat_id,
                "Threat": row["Threat"].strip(),
                "Category": row["Category"].strip(),
                "Asset": row["Asset"].strip(),
                "Impact": impact,
                "Likelihood": likelihood,
                "Recorded_Score": recorded_score,
                "Calculated_Score": calculated_score,
                "Recorded_Priority": recorded_priority,
                "Calculated_Priority": calculated_priority,
                "Score_Status": score_status,
                "Priority_Status": priority_status,
                "Status": row["Status"].strip(),
            })

    if not records:
        raise ValueError("Risk register contains no threats.")

    return records


def save_evidence(records):
    """Save calculated results as a separate CSV file."""

    EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)

    fields = list(records[0].keys())

    with EVIDENCE_FILE.open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)


def save_report(records):
    """Generate the Markdown risk assessment report."""

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    counts = Counter(
        record["Calculated_Priority"]
        for record in records
    )

    mismatches = [
        record for record in records
        if record["Score_Status"] != "MATCH"
        or record["Priority_Status"] != "MATCH"
    ]

    lines = [
        "# CyberShield AI Risk Assessment Report",
        "",
        "**Assessment ID:** AISEC-002",
        "**Assessment Type:** AI Security Threat Modelling",
        "**Target:** CyberShield Toy AI Application",
        "**Environment:** Local simulation",
        f"**Generated:** {datetime.now(timezone.utc).isoformat()}",
        "",
        "## 1. Executive Summary",
        "",
        f"Total threats assessed: {len(records)}",
        "",
        f"Recorded inconsistencies requiring review: {len(mismatches)}",
        "",
        "## 2. Risk Distribution",
        "",
        "| Priority | Number of threats |",
        "|---|---:|",
    ]

    for priority in PRIORITY_BANDS:
        lines.append(f"| {priority} | {counts[priority]} |")

    lines.extend([
        "",
        "## 3. Risk Register",
        "",
        "| ID | Impact | Likelihood | Score | Calculated Priority | Recorded Priority |",
        "|---|---:|---:|---:|---|---|",
    ])

    for item in records:
        lines.append(
            f"| {item['Threat_ID']} "
            f"| {item['Impact']} "
            f"| {item['Likelihood']} "
            f"| {item['Calculated_Score']} "
            f"| {item['Calculated_Priority']} "
            f"| {item['Recorded_Priority']} |"
        )

    lines.extend([
        "",
        "## 4. Inconsistencies Requiring Review",
        "",
    ])

    if mismatches:
        for item in mismatches:
            lines.append(
                f"- **{item['Threat_ID']} — {item['Threat']}**: "
                f"Calculated score {item['Calculated_Score']}, "
                f"priority {item['Calculated_Priority']}; "
                f"recorded score {item['Recorded_Score']}, "
                f"priority {item['Recorded_Priority']}."
            )
    else:
        lines.append("No score or priority mismatches found.")

    lines.extend([
        "",
        "## 5. Methodology",
        "",
        "Risk Score = Impact × Likelihood.",
        "",
        "- 1–4: Low",
        "- 5–9: Medium",
        "- 10–15: High",
        "- 16–25: Critical",
        "",
        "## 6. Recommendations",
        "",
        "1. Review all risk scoring inconsistencies.",
        "2. Validate impact and likelihood assumptions.",
        "3. Prioritise high and critical risks.",
        "4. Assign remediation owners.",
        "5. Reassess risks after remediation.",
        "6. Document residual risks.",
        "",
        "## 7. Limitations",
        "",
        "Risk scores represent provisional assessment judgements.",
        "They are not statistically measured attack probabilities.",
        "The assessment concerns a simulated AI application.",
        "It does not establish production AI security.",
        "",
        "**Prepared by:** CyberShield Security Solutions",
        "",
    ])

    REPORT_FILE.write_text(
        "\n".join(lines),
        encoding="utf-8"
    )


def main():
    try:
        records = load_risks()

        save_evidence(records)
        save_report(records)

    except (OSError, ValueError) as error:
        print(f"Risk assessment failed: {error}", file=sys.stderr)
        return 1

    mismatches = sum(
        record["Score_Status"] != "MATCH"
        or record["Priority_Status"] != "MATCH"
        for record in records
    )

    print("CyberShield AI Risk Assessment")
    print("=" * 36)
    print(f"Threats assessed: {len(records)}")
    print(f"Priority inconsistencies: {mismatches}")
    print(f"Evidence: {EVIDENCE_FILE}")
    print(f"Report: {REPORT_FILE}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
