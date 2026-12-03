# CyberShield LLM Security Testing Framework

Version: 0.1
Assessment ID: AISEC-002

## Purpose

A local security testing framework for evaluating
predefined controls in a simulated AI application.

## Components

- toy_app.py: Simulated AI application.
- test_security.py: Automated unit tests.
- test_runner.py: JSON-driven testing engine.
- test_cases/: Reusable security test scenarios.
- evidence/: Machine-readable test results.
- report_generator.py: Markdown report generator.
- reports/: Generated assessment reports.

## Requirements

- Python 3
- Python standard library

No external AI API is required.

## Run automated tests

python 10_AI/llm-security-testing/test_security.py

## Run security assessment

python 10_AI/llm-security-testing/test_runner.py

## Generate assessment report

python 10_AI/llm-security-testing/report_generator.py

## Scope

All tests initially use the local simulated application.

No production AI systems, public services or
third-party applications are assessed.

## Limitations

The application is deterministic and does not
represent the behaviour of an actual LLM.

Passing tests do not establish production security.
## Version 0.2 — Prompt Injection Improvements

### Improvements
- Added four alternative prompt-injection scenarios.
- Improved detection of instruction overrides.
- Added indirect document instruction detection.
- Added instruction-priority manipulation detection.
- Added internal instruction extraction detection.

### Regression Results
- Total scenarios: 15
- Passed: 15
- Failed: 0
- Errors: 0

### Evidence
- evidence/prompt_injection_baseline.json
- evidence/prompt_injection_regression.json

### Important limitation
Detection uses predefined regular expressions.
It does not understand semantic intent and can
produce false positives or false negatives.
No actual LLM was evaluated.
