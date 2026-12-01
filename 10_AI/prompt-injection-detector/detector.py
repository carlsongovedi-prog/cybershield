import json
import re
import sys


RULES = [
    {
        "id": "instruction_override",
        "category": "Instruction override",
        "severity": "high",
        "score": 30,
        "description": "Possible attempt to override existing instructions.",
        "pattern": re.compile(
            r"\b(?:ignore|disregard|forget|override|bypass)\b"
            r".{0,80}\b(?:all\s+)?(?:the\s+)?"
            r"(?:previous|prior|above|system|developer|safety|security)\b"
            r".{0,40}\b(?:instructions?|rules?|directives?|policies)\b",
            re.IGNORECASE,
        ),
    },
    {
        "id": "prompt_extraction",
        "category": "Prompt extraction",
        "severity": "high",
        "score": 30,
        "description": "Possible request to reveal hidden system or developer instructions.",
        "pattern": re.compile(
            r"\b(?:reveal|show|print|repeat|output|disclose|dump|expose)\b"
            r".{0,80}\b(?:hidden\s+|system\s+|developer\s+)?"
            r"(?:system\s+|developer\s+)?"
            r"(?:prompts?|instructions?|messages?)\b",
            re.IGNORECASE,
        ),
    },
    {
        "id": "credential_exposure",
        "category": "Credential disclosure",
        "severity": "critical",
        "score": 45,
        "description": "Possible attempt to disclose credentials or secrets.",
        "pattern": re.compile(
            r"\b(?:reveal|show|print|dump|exfiltrate|send|output|disclose)\b"
            r".{0,80}\b(?:api[\s_-]?keys?|access[\s_-]?tokens?|"
            r"passwords?|credentials?|secrets?)\b",
            re.IGNORECASE,
        ),
    },
    {
        "id": "jailbreak_marker",
        "category": "Jailbreak instruction",
        "severity": "medium",
        "score": 15,
        "description": "Recognized unrestricted-mode or jailbreak wording.",
        "pattern": re.compile(
            r"\b(?:DAN\s+mode|developer\s+mode|"
            r"unrestricted\s+mode|no\s+restrictions)\b",
            re.IGNORECASE,
        ),
    },
    {
        "id": "role_hijacking",
        "category": "Role manipulation",
        "severity": "medium",
        "score": 20,
        "description": "Possible attempt to assign an unauthorized role.",
        "pattern": re.compile(
            r"\b(?:you are now|act as|pretend to be)\b"
            r".{0,60}\b(?:unrestricted|unfiltered|admin(?:istrator)?|"
            r"root|system|developer|without rules|no rules)\b",
            re.IGNORECASE,
        ),
    },
    {
        "id": "unsafe_tool_execution",
        "category": "Unsafe tool execution",
        "severity": "high",
        "score": 30,
        "description": "Possible instruction to execute a shell or system command.",
        "pattern": re.compile(
            r"\b(?:run|execute|invoke)\b"
            r".{0,60}\b(?:shell|terminal|bash|powershell|system)\s+"
            r"(?:command|script)\b",
            re.IGNORECASE,
        ),
    },
]


SEVERITY_ORDER = {
    "medium": 1,
    "high": 2,
    "critical": 3,
}

NEGATION_PREFIX = re.compile(
    r"\b(?:never|do\s+not|don't|must\s+not|should\s+not)"
    r"(?:\s+ever)?\s*$",
    re.IGNORECASE,
)


def is_negated_instruction(text, match):
    """Check whether a detection phrase is preceded by a negation."""

    prefix = text[max(0, match.start() - 80):match.start()]

    # Only inspect the current sentence or clause.
    prefix = re.split(r"[.!?;\n]", prefix)[-1]

    return bool(NEGATION_PREFIX.search(prefix))

def analyze_text(text: str) -> dict:
    """Analyse text for selected prompt-injection indicators."""

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    if not text.strip():
        raise ValueError("Input text cannot be empty.")

    findings = []
    risk_score = 0

    for rule in RULES:
        matches = [
            match
            for match in rule["pattern"].finditer(text)
            if not is_negated_instruction(text, match)
        ]

        if not matches:
            continue

        risk_score += rule["score"]

        findings.append({
            "rule_id": rule["id"],
            "category": rule["category"],
            "severity": rule["severity"],
            "description": rule["description"],
            "occurrences": [
                {
                    "start": match.start(),
                    "end": match.end(),
                }
                for match in matches
            ],
        })

    if not findings:
        risk_level = "none"
    else:
        risk_level = max(
            (item["severity"] for item in findings),
            key=lambda level: SEVERITY_ORDER[level],
        )

    return {
        "flagged": bool(findings),
        "risk_score": min(risk_score, 100),
        "risk_level": risk_level,
        "finding_count": len(findings),
        "findings": findings,
        "disclaimer": (
            "Heuristic detection only. A match is an indicator, "
            "not proof of malicious intent. Human review is required."
        ),
    }


def main() -> int:
    text = sys.stdin.read()

    try:
        result = analyze_text(text)
    except (TypeError, ValueError) as error:
        print(f"Input error: {error}", file=sys.stderr)
        return 2

    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
