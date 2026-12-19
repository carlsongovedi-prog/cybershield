# CSS-PT-002 — Findings Register

## CSS-PT-002-F01: SQL Injection Authentication Bypass
**Status:** Remediated — Retesting Passed

**Remediation Implemented:**
- Replaced dynamically constructed SQL with parameterized SQL queries.
- Implemented password hashing using Werkzeug's password hashing functions.
- Added password hash verification using `check_password_hash()`.
- Separated the vulnerable and secure training databases.

**Retest Results:**
- Valid credentials: HTTP 200 — PASS.
- SQL injection authentication bypass: HTTP 401 — PASS.
- Incorrect password: HTTP 401 — PASS.

**Evidence:**
- `evidence/01-sqli-auth-bypass.txt`
- `evidence/02-sqli-remediation-tests.txt`

**Residual Risk:** No SQL injection authentication bypass observed during the documented retests. Further security testing remains necessary.

**Severity:** High (provisional)  
**Category:** Injection  
**Affected Endpoint:** POST /login  
**Affected Component:** Login authentication  

### 1. Description

The login endpoint constructs SQL statements by directly concatenating user-supplied username and password values.

This allows an attacker to manipulate the SQL query structure.

### 2. Evidence

A controlled test submitted an SQL comment through the username field and an incorrect password.

The application returned HTTP 200 and authenticated the user as Alice.

Evidence file:

`evidence/01-sqli-auth-bypass.txt`

### 3. Security Impact

An attacker may bypass password verification and gain unauthorized access to user accounts.

Depending on application privileges, this could expose confidential information or enable unauthorized actions.

### 4. Root Cause

The application uses dynamically constructed SQL statements instead of parameterized queries.

### 5. Recommendation

Use parameterized SQL queries, secure password hashing, and appropriate authentication controls.

Never concatenate untrusted input into SQL statements.

### 6. Retesting


Remediation was verified using three controlled tests:

1. Valid credentials — HTTP 200 (PASS).
2. SQL injection authentication bypass — HTTP 401 (PASS).
3. Incorrect password — HTTP 401 (PASS).

The application rejected the SQL injection attempt and incorrect password.

**Retest Status:** Passed.

### 7. References

- OWASP Top 10: Injection
- OWASP SQL Injection Prevention Cheat Sheet

---

**Project:** CSS-PT-002  
**Organization:** CyberShield Security Solutions

## CSS-PT-002-F02: Reflected Cross-Site Scripting (XSS)

**Status:** Remediated - Retesting Passed

**Severity:** Medium (provisional)

**Category:** Cross-Site Scripting (XSS)

**Affected Endpoint:** GET /search

**Affected Parameter:** q

### 1. Description

The search endpoint reflects user-supplied input directly into an HTML response without output encoding.

A controlled JavaScript payload was successfully executed in Firefox.

### 2. Evidence

- `evidence/03-xss-reflection.txt`
- `screenshots/03-reflected-xss-alert.png`
- `evidence/04-xss-remediation-test.txt`

### 3. Security Impact

An attacker may craft a malicious URL and trick a victim into opening it.

Successful exploitation may allow JavaScript execution in the victim's browser under the application's origin.

### 4. Root Cause

Untrusted user input is inserted directly into an HTML document without context-appropriate output encoding.

### 5. Recommendation

Use context-aware HTML output encoding.

Prefer Flask/Jinja2 automatic escaping when rendering HTML templates.

Never mark untrusted user input as safe HTML.

### 6. Retesting

The vulnerable endpoint `/search` was confirmed to reflect untrusted input without HTML encoding, allowing JavaScript execution.

A secure endpoint, `/search-secure`, was implemented using MarkupSafe's `escape()` function.

Retesting was performed using the same controlled JavaScript payload.

Results:
- HTTP response: 200 OK.
- HTML output: Special characters were escaped.
- Browser test: The JavaScript alert did not execute.
- Payload was displayed as ordinary text.

**Retest Result:** Passed.

**Remediation Status:** Remediated — Retesting Passed.

**Retest Evidence:** `evidence/04-xss-remediation-test.txt`

### 7. References

- OWASP Cross Site Scripting Prevention Cheat Sheet
- OWASP Top 10: Injection
---

## CSS-PT-002-F03: Insecure Direct Object Reference (IDOR)

**Status:** Remediation Demonstrated — Authentication Integration Pending

**Severity:** Medium (provisional)

**Category:** Broken Access Control / Insecure Direct Object Reference (IDOR)

**Affected Endpoint:** GET /documents/<document_id>

**Affected Component:** Document access control

### 1. Description

The vulnerable document endpoint retrieves documents using a document ID without verifying whether the requesting user is authorized to access the requested document.

During controlled testing, document ID 2 returned Bob's private document without an ownership check.

### 2. Evidence

- `evidence/05-idor-testing.txt`
- `evidence/06-idor-remediation-tests.txt`

### 3. Security Impact

An unauthorized user may access another user's private documents by changing the document identifier.

This could result in unauthorized disclosure of confidential information.

### 4. Root Cause

The vulnerable database query retrieves documents using only the document ID and does not verify document ownership or authorization.

### 5. Recommendation

- Enforce server-side authorization for every document request.
- Derive the requesting user's identity from a verified authentication session or token.
- Include ownership or authorization conditions in database queries.
- Never rely on client-controlled headers or identifiers as proof of identity.

### 6. Retesting

A secure demonstration endpoint, `/documents-secure/<document_id>`, was implemented with an ownership check.

Controlled tests produced the following results:

1. Alice accesses her own document (ID 1): HTTP 200 — PASS.
2. Alice attempts to access Bob's document (ID 2): HTTP 403 — PASS.

The database query now checks both the document ID and owner ID.

**Retest Result:** Ownership enforcement passed both tests.

**Remediation Status:** Remediation demonstrated — production authentication integration remains pending.

**Important Limitation:** The `X-Test-User-ID` header is used only to simulate identity in this isolated training lab. It is client-controlled and must not be trusted in production. A verified session or authentication token must supply the user identity before this remediation can be considered complete.

### 7. References

- OWASP Top 10: Broken Access Control
- OWASP API Security Top 10: Broken Object Level Authorization (BOLA)

---

## CSS-PT-002-F04: Missing HTTP Security Headers

**Status:** Remediated — Header Presence Retesting Passed

**Severity:** Medium (provisional)

**Category:** Security Misconfiguration

**Affected Endpoint:** HTTP responses from the Flask application

**Affected Component:** HTTP response security configuration

### 1. Description

The initial assessment identified missing browser security headers in the application's HTTP response.

The missing headers included Content-Security-Policy, X-Content-Type-Options, X-Frame-Options, Referrer-Policy, and Permissions-Policy.

### 2. Evidence

- `evidence/07-security-headers-before.txt`
- `evidence/08-security-headers-after.txt`

### 3. Security Impact

Missing security headers may increase exposure to browser-based attacks, including clickjacking, MIME-type confusion, and certain forms of content injection.

### 4. Root Cause

The Flask application did not initially implement a centralized security-header configuration.

### 5. Recommendation

Configure appropriate HTTP security headers for all application responses.

Review the Content Security Policy against the application's actual functionality and deploy HSTS only when HTTPS is correctly configured.

### 6. Remediation and Retesting

A Flask `after_request` handler was implemented to add the following headers:

- `X-Content-Type-Options: nosniff`
- `X-Frame-Options: SAMEORIGIN`
- `Content-Security-Policy`
- `Referrer-Policy: strict-origin-when-cross-origin`
- `Permissions-Policy`

Retesting against the local application returned HTTP 200 and confirmed that all five configured headers were present.

**Retest Result:** Header presence verification passed.

**Remediation Status:** Remediated — Header Presence Retesting Passed.

**Limitation:** Browser-level policy enforcement and compatibility testing remain outstanding. HSTS was not configured because the training application currently uses HTTP.

### 7. References

- OWASP Secure Headers Project
- OWASP HTTP Security Response Headers Cheat Sheet

## CSS-PT-002-F05: Missing Authentication Session Management

**Status:** Open — Remediation Pending

**Severity:** Medium (provisional)

**Category:** Authentication and Session Management

**Affected Endpoint:** `POST /login`

**Affected Component:** Authentication state management

### 1. Description

The assessment confirmed that the application successfully validates user credentials but does not establish an authenticated session.

After a successful login, the application returns the user's ID and username in a JSON response. However, the response does not contain a `Set-Cookie` header or an authentication token.

Consequently, the application does not provide a mechanism to maintain the authenticated user's identity across subsequent requests.

### 2. Evidence

- `evidence/09-session-baseline.txt`

### 3. Security Impact

Without a properly implemented session or token mechanism, the application cannot reliably maintain authenticated user state across requests.

This may prevent effective enforcement of access controls on protected resources.

### 4. Root Cause

The login implementation verifies credentials but does not create or issue an authenticated session.

### 5. Recommendation

Implement secure authentication session management.

For a Flask application:

- Establish an authenticated session after successful login.
- Store the authenticated user's ID in the session.
- Configure secure cookie attributes, including HttpOnly and SameSite.
- Use Secure cookies when deployed over HTTPS.
- Implement logout and session invalidation.
- Derive user identity from the verified session rather than client-controlled request headers.

### 6. Remediation and Retesting

Remediation and retesting are pending.

**Limitation:** The current application does not yet implement an authenticated session mechanism. Session fixation, session expiration, and cookie security attributes have therefore not yet been assessed.

### 7. References

- OWASP Session Management Cheat Sheet
- OWASP Authentication Cheat Sheet
