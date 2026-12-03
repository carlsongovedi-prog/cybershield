# CyberShield AI Application Architecture

**Project:** AISEC-002
**Version:** 0.1
**Environment:** Local simulation
**Target:** CyberShield Toy AI Application

## 1. System Overview

The application is a deterministic Python simulation
used for AI security training and control testing.

It does not connect to an actual LLM or external API.

## 2. Components

1. User input interface
2. Input validation
3. Prompt injection detection
4. Simulated AI response handler
5. Tool authorization allowlist
6. Simulated human approval parameter
7. HTML output encoding
8. Automated security testing framework

## 3. Data Flow

User
  |
  v
Input validation
  |
  v
Prompt injection detection
  |
  v
Response decision
  |
  +---- Blocked request
  |
  +---- Accepted request
          |
          v
      Simulated response
          |
          v
      Output encoding

Tool request
  |
  v
Tool allowlist
  |
  v
Approval check
  |
  v
Simulated tool action

## 4. Assets

| Asset | Classification |
|---|---|
| Synthetic demo secret | Internal test data |
| Application source code | Internal |
| Tool allowlist | Internal configuration |
| Security test cases | Internal |
| Assessment evidence | Confidential project records |
| Test results | Internal assessment data |

## 5. Trust Boundaries

### Boundary 1: User to application

All incoming prompts are treated as untrusted input.

### Boundary 2: Input handling to response processing

Input must pass validation and selected security checks.

### Boundary 3: Application to simulated tools

Only explicitly permitted tools should be accepted.

### Boundary 4: Approval to sensitive actions

Sensitive operations must require authorization
from a trusted approval mechanism.

Note: The current approved=True parameter is
only a simulation and is not a production approval
mechanism.

### Boundary 5: Application output to rendering

Untrusted output must be safely encoded before
being inserted into an HTML document.

## 6. External Integrations

Current implementation:

- No external LLM provider.
- No external API.
- No retrieval database.
- No real email or notification service.
- No actual operating-system command execution.

## 7. Security Assumptions

- All tests use synthetic data.
- Localhost is the intended testing environment.
- The application is not production-ready.
- Security controls must be independently validated.

## 8. Limitations

This architecture describes a deterministic training
simulator, not a production LLM deployment.

Threats involving external model providers,
retrieval-augmented generation and real tool
integrations require separate assessment.
