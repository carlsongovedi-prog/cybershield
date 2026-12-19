# CSS-PT-002 — Rules of Engagement

## 1. Engagement Information

- **Project ID:** CSS-PT-002
- **Project Name:** Web Application Penetration Testing
- **Organization:** CyberShield Security Solutions
- **Assessment Type:** Authorized Web Application Security Assessment
- **Environment:** Local isolated training environment
- **Status:** Planned

## 2. Assessment Objectives

The assessment aims to identify, validate, document and recommend remediation for common web application security vulnerabilities.

## 3. Authorized Target

- Deliberately vulnerable Flask training application.
- Local testing address: 127.0.0.1
- Testing environment: Kali Linux WSL.
- Testing must remain within the designated training application.

## 4. Scope of Testing

The assessment will cover:

1. SQL Injection.
2. Cross-Site Scripting (XSS).
3. Insecure Direct Object References (IDOR).
4. Authentication security.
5. Session management.
6. HTTP security headers.
7. Application security misconfiguration.

## 5. Out-of-Scope Activities

- Testing third-party websites.
- Testing public IP addresses.
- Testing systems without written authorization.
- Denial-of-service attacks.
- Destructive database operations.
- Accessing real customer information.

## 6. Testing Methodology

The assessment will follow these stages:

1. Reconnaissance.
2. Application mapping.
3. Vulnerability identification.
4. Controlled vulnerability validation.
5. Evidence collection.
6. Risk assessment.
7. Remediation recommendations.
8. Retesting.
9. Final reporting.

## 7. Evidence Management

- Store evidence in the project's evidence directory.
- Record testing procedures and observations.
- Avoid collecting real personal information.
- Protect any credentials used in the training environment.

## 8. Risk Classification

Findings will be classified as:

- Critical
- High
- Medium
- Low
- Informational

Severity will consider technical impact, exploitability and business context.

## 9. Reporting

A final report will document:

- Executive summary.
- Assessment scope.
- Testing methodology.
- Identified vulnerabilities.
- Evidence.
- Risk ratings.
- Remediation recommendations.
- Retesting results.

## 10. Authorization Statement

This project is a controlled educational assessment of a deliberately vulnerable application running locally.

Testing outside this defined environment requires separate explicit written authorization.

---

**Prepared by:** CyberShield Security Solutions  
**Project Reference:** CSS-PT-002

