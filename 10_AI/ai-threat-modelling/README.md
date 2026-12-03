# CyberShield AI Threat Modelling & Risk Assessment

**Assessment ID:** AISEC-002  
**Project:** CyberShield Security Solutions  
**Environment:** Local AI security training simulation

## 1. Overview

This project demonstrates a structured approach to identifying, scoring, prioritising, and documenting security risks in an AI application.

It includes an automated risk calculator, a documented scoring methodology, a risk register, test coverage, and generated assessment evidence.

## 2. Project Structure

- `models/architecture.md` — AI application architecture.
- `models/risk_methodology.md` — risk scoring methodology.
- `risk_register.csv` — identified security threats.
- `risk_calculator.py` — automated risk scoring and validation.
- `test_risk_calculator.py` — automated unit tests.
- `evidence/scored_risk_register.csv` — calculated risk evidence.
- `reports/risk_assessment.md` — generated assessment report.

## 3. Risk Calculation

Impact and likelihood are rated from 1 to 5.

Risk Score = Impact × Likelihood

Priority classifications:

- 1–4: Low
- 5–9: Medium
- 10–15: High
- 16–25: Critical

## 4. Running the Assessment

From the repository root:

```bash
python 10_AI/ai-threat-modelling/risk_calculator.py
```

## 5. Running Tests

```bash
python 10_AI/ai-threat-modelling/test_risk_calculator.py
```

## 6. Assessment Results

- Threats assessed: 8
- Automated tests: 8 passed
- Score mismatches: 0
- Priority mismatches: 0

## 7. Limitations

This is a local training simulation. Risk ratings are provisional professional judgements, not statistically measured probabilities. The results do not constitute a production AI security audit or demonstrate that the identified risks have been remediated.

## 8. Professional Application

This project demonstrates foundational capabilities in:

- AI security threat modelling
- Risk identification and classification
- Risk scoring automation
- Evidence management
- Security assessment reporting
- Automated validation and testing
